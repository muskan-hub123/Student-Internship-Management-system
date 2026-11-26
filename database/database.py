
import sqlite3
from pathlib import Path


class Database:

    def __init__(self):

        # Database file location
        project_folder = Path(__file__).resolve().parent.parent
        self.db_path = project_folder / "internship.db"

        # Connect to database
        self.connection = sqlite3.connect(self.db_path)

        # Enable foreign keys
        self.connection.execute("PRAGMA foreign_keys = ON")

        self.cursor = self.connection.cursor()

        # Create tables
        self.create_tables()

    def create_tables(self):

        # Admin Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Student Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Company Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS companies (
                company_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Internship Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS internships (
                internship_id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_id INTEGER,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'Pending',
                FOREIGN KEY (company_id)
                REFERENCES companies(company_id)
            )
        """)

        # Application Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                application_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                internship_id INTEGER,
                status TEXT DEFAULT 'Pending',
                FOREIGN KEY (student_id)
                REFERENCES students(student_id),
                FOREIGN KEY (internship_id)
                REFERENCES internships(internship_id)
            )
        """)

        self.connection.commit()

        print("All database tables created successfully!")

    def close_connection(self):
        self.connection.close()
