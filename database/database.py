
import hashlib
import os
import sqlite3
from pathlib import Path

if os.name == "nt":
    data_root = Path(
        os.environ.get(
            "LOCALAPPDATA",
            Path.home() / "AppData" / "Local"
        )
    )
else:
    data_root = Path(
        os.environ.get(
            "XDG_DATA_HOME",
            Path.home() / ".local" / "share"
        )
    )

DB_FOLDER = data_root / "StudentInternshipManagementSystem"
DB_FOLDER.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_FOLDER / "internship.db"
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_password(password: str) -> str:
    return hashlib.sha256(str(password).encode()).hexdigest()


def init_db():
    conn = get_connection()

    try:
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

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
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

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
                FOREIGN KEY (company_id)
                    REFERENCES companies(company_id)
                    ON DELETE CASCADE
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                application_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                internship_id INTEGER NOT NULL,
                status TEXT DEFAULT 'Pending'
                    CHECK(status IN ('Pending', 'Accepted', 'Rejected')),
                UNIQUE(student_id, internship_id),
                FOREIGN KEY (student_id)
                    REFERENCES students(student_id)
                    ON DELETE CASCADE,
                FOREIGN KEY (internship_id)
                    REFERENCES internships(internship_id)
                    ON DELETE CASCADE
            )
        """)

        # Add missing company columns without deleting existing data
        company_columns = {
            row["name"]
            for row in cur.execute("PRAGMA table_info(companies)")
        }

        for column in ("phone", "address", "website", "description"):
            if column not in company_columns:
                cur.execute(f"ALTER TABLE companies ADD COLUMN {column} TEXT")

        # Add missing internship columns without deleting existing data
        internship_columns = {
            row["name"]
            for row in cur.execute("PRAGMA table_info(internships)")
        }

        for column in ("location", "stipend", "duration", "deadline"):
            if column not in internship_columns:
                cur.execute(f"ALTER TABLE internships ADD COLUMN {column} TEXT")

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


class Database:
    def __init__(self):
        init_db()
        self.db_path = DB_PATH
        self.connection = get_connection()
        self.cursor = self.connection.cursor()

    def close_connection(self):
        self.connection.close()
