
from database.database import Database


class Admin:
    """Manage admin login and system records."""

    def __init__(self):
        self.db = Database()
        self.create_default_admin()

    def create_default_admin(self):
        """Create a default admin account if none exists."""

        self.db.cursor.execute(
            """
            INSERT OR IGNORE INTO admins (username, password)
            VALUES (?, ?)
            """,
            ("admin", "admin123")
        )

        self.db.connection.commit()

    def username_exists(self, username):
        self.db.cursor.execute(
            "SELECT 1 FROM admins WHERE username = ?",
            (username.strip(),)
        )
        return self.db.cursor.fetchone() is not None

    def login(self, username, password):
        """Check admin login details."""

        self.db.cursor.execute(
            """
            SELECT * FROM admins
            WHERE username = ? AND password = ?
            """,
            (username, password)
        )

        return self.db.cursor.fetchone() is not None

    def view_students(self):
        """Display all registered students."""

        self.db.cursor.execute("SELECT * FROM students")
        return self.db.cursor.fetchall()

    def view_companies(self):
        """Display all registered companies."""

        self.db.cursor.execute("SELECT * FROM companies")
        return self.db.cursor.fetchall()

    
    
    def view_internships(self):
        self.db.cursor.execute("""
            SELECT
                internship_id,
                company_id,
                title,
                description,
                location,
                stipend,
                duration,
                deadline,
                status
            FROM internships
        """)
        return self.db.cursor.fetchall()



    def view_applications(self):
        """Display all internship applications."""

        self.db.cursor.execute("SELECT * FROM applications")
        return self.db.cursor.fetchall()

    def update_internship_status(self, internship_id, status):
        """Approve or reject an internship."""

        if status not in ("Approved", "Rejected"):
            return False

        self.db.cursor.execute(
            """
            UPDATE internships
            SET status = ?
            WHERE internship_id = ?
            """,
            (status, internship_id)
        )

        self.db.connection.commit()

        return self.db.cursor.rowcount > 0

    def close(self):
        """Close database connection."""

        self.db.close_connection()
