
from database.database import get_connection, hash_password
from utils.validators import validate_name, validate_email, validate_password


class Student:

    def __init__(self, student_id=None, name="", email="", password=""):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.password = password

    def register(self):
        if not self.name or not self.email or not self.password:
            return False, "Please fill in all required fields."
        if not validate_name(self.name):
            return False, "Name must contain at least 2 letters and may include spaces, hyphens or apostrophes."
        if not validate_email(self.email):
            return False, "Please enter a valid email address."
        if not validate_password(self.password):
            return False, "Password must be at least 8 characters and include at least one letter and one number."

        self.name = self.name.strip()
        self.email = self.email.strip().lower()
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT 1 FROM students WHERE lower(email)=?",
                (self.email,)
            )
            if cursor.fetchone():
                return False, "This email is already registered."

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

    def email_exists(self, email):
        """Return True when a student account exists for this email."""
        if not email:
            return False
        connection = get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT 1 FROM students WHERE lower(email)=?",
                (email.strip().lower(),)
            )
            return cursor.fetchone() is not None
        finally:
            connection.close()

    def login(self, email, password):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT student_id, name, email, password
                FROM students
                WHERE lower(email) = ?
            """, (email.strip().lower(),))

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
        if (
            self.student_id is None
            or not validate_name(name)
            or not validate_email(email)
        ):
            return False

        name = name.strip()
        email = email.strip().lower()
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT 1 FROM students
                WHERE lower(email) = ? AND student_id != ?
            """, (email, self.student_id))
            if cursor.fetchone():
                return False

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
                SELECT
                    internships.internship_id,
                    companies.name,
                    internships.title,
                    internships.description,
                    internships.location,
                    internships.stipend,
                    internships.duration,
                    internships.deadline,
                    internships.status
                FROM internships
                JOIN companies
                    ON internships.company_id = companies.company_id
                WHERE internships.status = 'Approved'
                ORDER BY internships.internship_id DESC
            """)

            return cursor.fetchall()

        except Exception as error:
            print("Internship Error:", error)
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
