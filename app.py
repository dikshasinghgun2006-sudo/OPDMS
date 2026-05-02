import os
import csv
import io
from datetime import datetime
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session, flash, Response, jsonify
from flask_bcrypt import Bcrypt
import mysql.connector
from mysql.connector import Error
import sqlite3

from config import Config

app = Flask(__name__)
app.config.from_object(Config)
bcrypt = Bcrypt(app)

# Ensure export directory exists
os.makedirs(app.config['EXPORT_DIR'], exist_ok=True)

# Helper: Database Connection
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host=app.config['MYSQL_HOST'],
            user=app.config['MYSQL_USER'],
            password=app.config['MYSQL_PASSWORD'],
            database=app.config['MYSQL_DB'],
            port=app.config['MYSQL_PORT'],
            autocommit=True
        )
        return conn
    except Error:
        try:
            conn = sqlite3.connect('opdms.db', check_same_thread=False)
            conn.row_factory = sqlite3.Row
            return conn
        except Exception:
            return None

def is_mysql_conn(conn):
    return hasattr(conn, 'commit') and not isinstance(conn, sqlite3.Connection)

# Helper: Initialize DB
def init_db():
    conn = get_db_connection()
    if not conn: return False
    try:
        is_mysql = is_mysql_conn(conn)
        cursor = conn.cursor()
        
        auto_inc = "AUTO_INCREMENT" if is_mysql else "AUTOINCREMENT"
        
        cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY {auto_inc},
                username VARCHAR(50) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                role VARCHAR(20) DEFAULT 'receptionist'
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                patient_id VARCHAR(20) PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                admission_date DATE NOT NULL,
                age INT NOT NULL,
                disease VARCHAR(200) NOT NULL,
                fees_amount DECIMAL(10,2) NOT NULL,
                discharge_date DATE
            )
        """)
        
        # Check for default admin
        query = "SELECT id FROM users WHERE username = %s" if is_mysql else "SELECT id FROM users WHERE username = ?"
        cursor.execute(query, (Config.DEFAULT_ADMIN_USERNAME,))
        if not cursor.fetchone():
            hash_pw = bcrypt.generate_password_hash(Config.DEFAULT_ADMIN_PASSWORD).decode('utf-8')
            ins_query = "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)" if is_mysql else "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)"
            cursor.execute(ins_query, (Config.DEFAULT_ADMIN_USERNAME, hash_pw, 'admin'))
            if not is_mysql: conn.commit()
            
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"DB Init Error: {e}")
        return False

# Middleware: Auth
def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please log in first", "danger")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrap

# Routes
@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True) if is_mysql_conn(conn) else conn.cursor()
            query = "SELECT * FROM users WHERE username = %s" if is_mysql_conn(conn) else "SELECT * FROM users WHERE username = ?"
            cursor.execute(query, (username,))
            user = cursor.fetchone()
            if user and bcrypt.check_password_hash(user['password_hash'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['role'] = user['role']
                flash("Login successful", "success")
                return redirect(url_for('dashboard'))
            flash("Invalid credentials", "danger")
            conn.close()
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/patients/insert', methods=['GET', 'POST'])
@login_required
def insert_patient():
    if request.method == 'POST':
        data = request.form
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            q = "INSERT INTO patients (patient_id, name, admission_date, age, disease, fees_amount, discharge_date) VALUES (%s, %s, %s, %s, %s, %s, %s)" if is_mysql_conn(conn) else "INSERT INTO patients (patient_id, name, admission_date, age, disease, fees_amount, discharge_date) VALUES (?, ?, ?, ?, ?, ?, ?)"
            try:
                cursor.execute(q, (data['patient_id'], data['name'], data['admission_date'], data['age'], data['disease'], data['fees_amount'], data['discharge_date'] or None))
                if not is_mysql_conn(conn): conn.commit()
                flash("Patient Added Successfully", "success")
            except Exception as e:
                flash(f"Error: {e}", "danger")
            conn.close()
    return render_template('insert_patient.html')

@app.route('/patients/update', methods=['GET', 'POST'])
@login_required
def update_patient():
    patient = None
    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        action = request.form.get('action')
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True) if is_mysql_conn(conn) else conn.cursor()
            if action == 'search':
                q = "SELECT * FROM patients WHERE patient_id = %s" if is_mysql_conn(conn) else "SELECT * FROM patients WHERE patient_id = ?"
                cursor.execute(q, (patient_id,))
                patient = cursor.fetchone()
                if not patient: flash("Patient Not Found", "warning")
            elif action == 'save':
                d = request.form
                q = "UPDATE patients SET name=%s, admission_date=%s, age=%s, disease=%s, fees_amount=%s, discharge_date=%s WHERE patient_id=%s" if is_mysql_conn(conn) else "UPDATE patients SET name=?, admission_date=?, age=?, disease=?, fees_amount=?, discharge_date=? WHERE patient_id=?"
                cursor.execute(q, (d['name'], d['admission_date'], d['age'], d['disease'], d['fees_amount'], d['discharge_date'] or None, patient_id))
                if not is_mysql_conn(conn): conn.commit()
                flash("Updated Successfully", "success")
            conn.close()
    return render_template('update_patient.html', patient=patient)

@app.route('/patients/delete', methods=['GET', 'POST'])
@login_required
def delete_patient():
    patient = None
    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        action = request.form.get('action')
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True) if is_mysql_conn(conn) else conn.cursor()
            if action == 'search':
                q = "SELECT name FROM patients WHERE patient_id = %s" if is_mysql_conn(conn) else "SELECT name FROM patients WHERE patient_id = ?"
                cursor.execute(q, (patient_id,))
                patient = cursor.fetchone()
                if not patient: flash("Patient Not Found", "warning")
            elif action == 'confirm':
                q = "DELETE FROM patients WHERE patient_id = %s" if is_mysql_conn(conn) else "DELETE FROM patients WHERE patient_id = ?"
                cursor.execute(q, (patient_id,))
                if not is_mysql_conn(conn): conn.commit()
                flash("Deleted Successfully", "success")
            conn.close()
    return render_template('delete_patient.html', patient=patient)

@app.route('/patients/view', methods=['GET', 'POST'])
@login_required
def view_patient():
    patients = []
    patient = None
    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True) if is_mysql_conn(conn) else conn.cursor()
            q = "SELECT * FROM patients WHERE patient_id = %s" if is_mysql_conn(conn) else "SELECT * FROM patients WHERE patient_id = ?"
            cursor.execute(q, (patient_id,))
            patient = cursor.fetchone()
            conn.close()
    else:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True) if is_mysql_conn(conn) else conn.cursor()
            cursor.execute("SELECT * FROM patients")
            patients = cursor.fetchall()
            conn.close()
    return render_template('view_patient.html', patients=patients, patient=patient)

@app.route('/export')
@login_required
def export_csv():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True) if is_mysql_conn(conn) else conn.cursor()
        cursor.execute("SELECT * FROM patients")
        data = cursor.fetchall()
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(['ID', 'Name', 'Admission', 'Age', 'Disease', 'Fees', 'Discharge'])
        for r in data:
            writer.writerow([r['patient_id'], r['name'], r['admission_date'], r['age'], r['disease'], r['fees_amount'], r['discharge_date']])
        conn.close()
        return Response("\ufeff" + output.getvalue(), mimetype="text/csv", headers={"Content-disposition": "attachment; filename=patients.csv"})
    return "Error"

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    if init_db():
        app.run(debug=True, port=5000)
