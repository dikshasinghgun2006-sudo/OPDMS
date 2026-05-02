# 🏥 OPDMS - Outpatient Department Management System

A complete Hospital Management Web Application for managing outpatient records with secure authentication, CRUD operations, and CSV export capabilities.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-green?style=for-the-badge&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=for-the-badge&logo=mysql&logoColor=white)

---

## ✨ Features

### 🔐 Authentication System
- Secure login with password hashing (Werkzeug)
- Admin-only receptionist account creation (no public signup)
- Security question-based password reset (3-step flow)
- Session-based route protection
- Auto-logout on session expiry

### 📊 Dashboard
- Real-time patient statistics with animated counters
- Quick action cards for all operations
- Role-based menu (admin gets extra options)

### 🗃️ Patient Management (CRUD)
- **Insert** – Register new patients with validation
- **Update** – Search & edit patient records
- **Delete** – Safe deletion with confirmation
- **View** – Single patient search + all patients table

### 📥 CSV Export
- Excel-compatible CSV with BOM encoding
- Downloadable + saved to `exports/` directory
- Timestamped filenames

### 🛡️ Security
- Parameterized SQL queries (SQL injection prevention)
- Password hashing with Werkzeug
- Flask session management
- All routes protected with login decorator

---

## 📁 Project Structure

```
OPDMS/
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── database.sql            # MySQL schema script
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── exports/                # CSV export directory
├── static/
│   ├── css/
│   │   └── style.css       # Premium hospital theme
│   └── js/
│       └── main.js         # Client-side interactions
└── templates/
    ├── base.html            # Base template
    ├── navbar.html          # Navigation partial
    ├── login.html           # Login page
    ├── signup.html          # Admin signup page
    ├── forgot_password.html # Password reset (3-step)
    ├── dashboard.html       # Main dashboard
    ├── insert_patient.html  # Insert patient form
    ├── update_patient.html  # Update patient form
    ├── delete_patient.html  # Delete with confirmation
    └── view_patient.html    # View single/all patients
```

---

## 🚀 Setup Instructions

### Prerequisites
- **Python 3.8+** installed
- **MySQL 8.0+** installed and running
- **pip** (Python package manager)

### Step 1: Clone/Download the Project
```bash
cd c:\Users\Pratham\OneDrive\Desktop\OPDMS
```

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Setup MySQL Database

**Option A: Using the SQL Script**
```bash
mysql -u root -p < database.sql
```

**Option B: The app auto-creates tables on first run**  
Just make sure MySQL is running — the app will create the `opdms_db` database and all tables automatically.

### Step 4: Configure Database Credentials
Edit `config.py` and update your MySQL credentials:
```python
MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'your_mysql_password'  # ← UPDATE THIS
MYSQL_DB = 'opdms_db'
MYSQL_PORT = 3306
```

### Step 5: Run the Application
```bash
python app.py
```

### Step 6: Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🔑 Default Login Credentials

| Role   | Username | Password   |
| ------ | -------- | ---------- |
| Admin  | admin    | Admin@123  |

> ⚠️ **Change the admin password after first login!**
>
> The admin account is created automatically on first run.  
> Security Question: "What is the name of this hospital system?"  
> Security Answer: "opdms"

---

## 🎯 Usage Guide

### As Admin:
1. Login with admin credentials
2. Create receptionist accounts via **Create Staff Account**
3. Perform all patient CRUD operations
4. Export data to CSV

### As Receptionist:
1. Login with credentials provided by admin
2. Insert, update, delete, and view patient records
3. Export data to CSV

---

## 🎨 UI Theme
- **Dark Mode** with medical teal/blue gradients
- **Glassmorphism** cards with backdrop blur
- **Animated counters** on dashboard
- **Responsive design** for mobile & desktop
- **Micro-animations** for premium feel

---

## 📄 License
This project is for educational purposes.
