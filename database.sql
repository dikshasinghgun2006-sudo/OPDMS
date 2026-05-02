CREATE DATABASE IF NOT EXISTS opdms_db;
USE opdms_db;

-- Table for Staff Authentication (Users)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'receptionist') NOT NULL DEFAULT 'receptionist',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table for Patient Records
CREATE TABLE IF NOT EXISTS patients (
    patient_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    admission_date DATE NOT NULL,
    age INT NOT NULL,
    disease VARCHAR(200) NOT NULL,
    fees_amount DECIMAL(10, 2) NOT NULL,
    discharge_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Default Admin User (username: admin, password: Admin@123)
-- The password hash here matches 'Admin@123' hashed with Flask-Bcrypt
INSERT IGNORE INTO users (username, password_hash, role) 
VALUES ('admin', '$2b$12$6/9qI5P9BvXfH7G8Z/O9P.yT3I8cO2zW.m8vW3x.G8j9H.fQ.Q7k2', 'admin');
