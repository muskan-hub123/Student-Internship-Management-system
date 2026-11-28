import sqlite3
from pathlib import Path


class Student:

    def __init__(self, student_id=None, name="", email="", password=""):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.password = password
        self.db_path = Path(__file__).resolve().parent.parent / "internship.db"

    def register(self):
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO students (name, email, password)
                VALUES (?, ?, ?)
            """, (self.name, self.email, self.password))

            connection.commit()
            self.student_id = cursor.lastrowid
            return True, "Registration successful!"

        except sqlite3.IntegrityError:
            return False, "Email already exists."

        except sqlite3.Error as error:
            return False, str(error)

        finally:
            connection.close()

    def login(self, email, password):
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT student_id, name, email, password
                FROM students
                WHERE email = ? AND password = ?
            """, (email, password))

            student = cursor.fetchone()

            if student:
                self.student_id = student[0]
                self.name = student[1]
                self.email = student[2]
                self.password = student[3]
                return True

            return False

        finally:
            connection.close()

    def view_profile(self):
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT student_id, name, email
                FROM students
                WHERE student_id = ?
            """, (self.student_id,))

            return cursor.fetchone()

        finally:
            connection.close()

    def update_profile(self, name, email):
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                UPDATE students
                SET name = ?, email = ?
                WHERE student_id = ?
            """, (name, email, self.student_id))

            connection.commit()

            if cursor.rowcount > 0:
                self.name = name
                self.email = email
                return True

            return False

        except sqlite3.IntegrityError:
            return False

        finally:
            connection.close()

    def view_approved_internships(self):
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT internship_id, title, description
                FROM internships
                WHERE status = 'Approved'
            """)

            return cursor.fetchall()

        except sqlite3.Error as error:
            print("Database Error:", error)
            return []

        finally:
            connection.close()

    def apply_for_internship(self, internship_id):
        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT internship_id
                FROM internships
                WHERE internship_id = ? AND status = 'Approved'
            """, (internship_id,))

            if not cursor.fetchone():
                return False, "Internship is not available."

            cursor.execute("""
                SELECT application_id
                FROM applications
                WHERE student_id = ? AND internship_id = ?
            """, (self.student_id, internship_id))

            if cursor.fetchone():
                return False, "You have already applied."

            cursor.execute("""
                INSERT INTO applications (student_id, internship_id)
                VALUES (?, ?)
            """, (self.student_id, internship_id))

            connection.commit()
            return True, "Application submitted successfully!"

        except sqlite3.Error as error:
            return False, str(error)

        finally:
            connection.close()
    
    def view_my_applications(self):
        if self.student_id is None:
            return []

        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        try:
            cursor.execute("""
                SELECT
                    applications.application_id,
                    internships.title,
                    companies.name,
                    applications.status
                FROM applications
                JOIN internships
                    ON applications.internship_id = internships.internship_id
                JOIN companies
                    ON internships.company_id = companies.company_id
                WHERE applications.student_id = ?
                ORDER BY applications.application_id DESC
            """, (self.student_id,))

            return cursor.fetchall()

        except sqlite3.Error as error:
            print("Database Error:", error)
            return []

        finally:
            connection.close()