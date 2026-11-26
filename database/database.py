import sqlite3
import os
import hashlib
from pathlib import Path

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "shared.db"))

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def hash_password(password: str) -> str:
    return hashlib.sha256(str(password).encode()).hexdigest()

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS admins (
        admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS companies (
        company_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        phone TEXT,
        address TEXT,
        website TEXT,
        description TEXT
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS internships (
        internship_id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        location TEXT,
        stipend TEXT,
        duration TEXT,
        deadline TEXT,
        status TEXT DEFAULT 'Pending',
        FOREIGN KEY (company_id) REFERENCES companies(company_id) ON DELETE CASCADE
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        application_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        internship_id INTEGER NOT NULL,
        status TEXT DEFAULT 'Pending' CHECK(status IN ('Pending','Accepted','Rejected')),
        UNIQUE(student_id, internship_id),
        FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
        FOREIGN KEY (internship_id) REFERENCES internships(internship_id) ON DELETE CASCADE
    )""")
    conn.commit()
    conn.close()

class Database:
    def __init__(self):
        project_folder = Path(__file__).resolve().parent.parent
        self.db_path = project_folder / "shared.db"
        self.connection = sqlite3.connect(self.db_path)
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.cursor = self.connection.cursor()
        self.create_tables()

    def create_tables(self):
        init_db()
        print("All database tables created successfully!")

    def close_connection(self):
        self.connection.close()