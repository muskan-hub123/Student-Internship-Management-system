
from database.database import get_connection, hash_password


class Student:

    def __init__(self, student_id=None, name="", email="", password=""):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.password = password

    def register(self):
        if not self.name or not self.email or not self.password:
            return False, "All fields are required."

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO students (name, email, password)
                VALUES (?, ?, ?)
            """, (
                self.name,
                self.email,
                hash_password(self.password)
            ))

            connection.commit()
            self.student_id = cursor.lastrowid

            return True, "Registration successful!"

        except Exception as error:
            if "UNIQUE constraint failed" in str(error):
                return False, "Email already exists."
            return False, str(error)

        finally:
            connection.close()

    def login(self, email, password):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT student_id, name, email, password
                FROM students
                WHERE email = ?
            """, (email,))

            student = cursor.fetchone()

            if not student:
                return False

            stored_password = student["password"]
            hashed_password = hash_password(password)

            # Support old plaintext passwords and hashed passwords
            if stored_password != hashed_password:
                if stored_password != password:
                    return False

                # Upgrade old plaintext password after successful login
                cursor.execute("""
                    UPDATE students
                    SET password = ?
                    WHERE student_id = ?
                """, (hashed_password, student["student_id"]))

                connection.commit()

            self.student_id = student["student_id"]
            self.name = student["name"]
            self.email = student["email"]
            self.password = hashed_password

            return True

        finally:
            connection.close()

    def view_profile(self):
        if self.student_id is None:
            return None

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT student_id, name, email
                FROM students
                WHERE student_id = ?
            """, (self.student_id,))

            return cursor.fetchone()

        finally:
            connection.close()

    def update_profile(self, name, email):
        if self.student_id is None or not name or not email:
            return False

        connection = get_connection()

        try:
            cursor = connection.cursor()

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

        except Exception:
            return False

        finally:
            connection.close()

    def view_approved_internships(self):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT internship_id, title, description
                FROM internships
                WHERE status = 'Approved'
                ORDER BY internship_id DESC
            """)

            return cursor.fetchall()

        except Exception:
            return []

        finally:
            connection.close()

    def apply_for_internship(self, internship_id):
        if self.student_id is None:
            return False, "Please login first."

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT internship_id
                FROM internships
                WHERE internship_id = ? AND status = 'Approved'
            """, (internship_id,))

            if not cursor.fetchone():
                return False, "Internship is not available."

            cursor.execute("""
                INSERT INTO applications (student_id, internship_id)
                VALUES (?, ?)
            """, (self.student_id, internship_id))

            connection.commit()

            return True, "Application submitted successfully!"

        except Exception as error:
            if "UNIQUE constraint failed" in str(error):
                return False, "You have already applied."

            return False, str(error)

        finally:
            connection.close()

    def view_my_applications(self):
        if self.student_id is None:
            return []

        connection = get_connection()

        try:
            cursor = connection.cursor()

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

        except Exception:
            return []

        finally:
            connection.close()
