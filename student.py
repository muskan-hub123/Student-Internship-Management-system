from database.database import get_connection


class Student:

    def __init__(
        self,
        student_id=None,
        name=None,
        email=None,
        password=None,
        university=None,
        degree=None,
        semester=None,
        skills=None,
        cgpa=None
    ):

        self.student_id = student_id
        self.name = name
        self.email = email
        self.password = password
        self.university = university
        self.degree = degree
        self.semester = semester
        self.skills = skills
        self.cgpa = cgpa

    # ---------------- REGISTER ----------------

    def register(self):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            cursor.execute("""
                INSERT INTO students
                (
                    name,
                    email,
                    password,
                    university,
                    degree,
                    semester,
                    skills,
                    cgpa
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                self.name,
                self.email,
                self.password,
                self.university,
                self.degree,
                self.semester,
                self.skills,
                self.cgpa
            ))

            connection.commit()

            self.student_id = cursor.lastrowid

            return True

        except Exception as e:

            print("Registration failed:", e)

            return False

        finally:

            connection.close()

    # ---------------- LOGIN ----------------

    @staticmethod
    def login(email, password):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM students
            WHERE email = ?
            AND password = ?
        """, (email, password))

        student = cursor.fetchone()

        connection.close()

        return student

    # ---------------- UPDATE PROFILE ----------------

    def update_profile(self):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE students

            SET
                name = ?,
                university = ?,
                degree = ?,
                semester = ?,
                skills = ?,
                cgpa = ?

            WHERE student_id = ?
        """, (
            self.name,
            self.university,
            self.degree,
            self.semester,
            self.skills,
            self.cgpa,
            self.student_id
        ))

        connection.commit()
        connection.close()

    # ---------------- SEARCH INTERNSHIPS ----------------

    @staticmethod
    def search_internships(keyword=""):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                internships.internship_id,
                internships.title,
                companies.company_name,
                internships.description,
                internships.required_skills,
                internships.duration,
                internships.stipend,
                internships.deadline
            FROM internships

            JOIN companies
            ON internships.company_id =
               companies.company_id

            WHERE internships.status = 'Approved'

            AND (
                internships.title LIKE ?
                OR internships.required_skills LIKE ?
            )
        """, (
            "%" + keyword + "%",
            "%" + keyword + "%"
        ))

        internships = cursor.fetchall()

        connection.close()

        return internships

    # ---------------- APPLY ----------------

    def apply_for_internship(self, internship_id):

        from datetime import date

        connection = get_connection()
        cursor = connection.cursor()

        try:

            cursor.execute("""
                INSERT INTO applications
                (
                    student_id,
                    internship_id,
                    application_date,
                    status
                )
                VALUES (?, ?, ?, ?)
            """, (
                self.student_id,
                internship_id,
                date.today().isoformat(),
                "Pending"
            ))

            connection.commit()

            return True

        except Exception as e:

            print("Application failed:", e)

            return False

        finally:

            connection.close()

    # ---------------- VIEW APPLICATIONS ----------------

    def view_applications(self):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                applications.application_id,
                internships.title,
                companies.company_name,
                applications.application_date,
                applications.status

            FROM applications

            JOIN internships
            ON applications.internship_id =
               internships.internship_id

            JOIN companies
            ON internships.company_id =
               companies.company_id

            WHERE applications.student_id = ?
        """, (self.student_id,))

        applications = cursor.fetchall()

        connection.close()

        return applications