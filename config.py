import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-opdms-key-2026')
    
    # MySQL Configuration
    MYSQL_HOST = os.environ.get('MYSQL_HOST', 'localhost')
    MYSQL_USER = os.environ.get('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', 'root123')
    MYSQL_DB = os.environ.get('MYSQL_DB', 'opdms_db')
    MYSQL_PORT = int(os.environ.get('MYSQL_PORT', 3306))
    
    # Path Configuration
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    EXPORT_DIR = os.path.join(BASE_DIR, 'exports')
    
    # Default Admin Settings
    DEFAULT_ADMIN_USERNAME = 'admin'
    DEFAULT_ADMIN_PASSWORD = 'Admin@123'
    DEFAULT_ADMIN_EMAIL = 'admin@hospital.com'
    DEFAULT_ADMIN_FULLNAME = 'System Administrator'
    DEFAULT_ADMIN_SECURITY_QUESTION = 'What is your favorite medical tool?'
    DEFAULT_ADMIN_SECURITY_ANSWER = 'stethoscope'
