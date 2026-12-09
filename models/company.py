
import re
from database.database import get_connection, hash_password, init_db
from utils.validators import validate_name, validate_email, validate_password


VALID_STATUS = {"Pending", "Accepted", "Rejected"}
EMAIL_RE = re.compile(r"^[\w.-]+@[\w.-]+\.\w+$")


class Company:

    def __init__(
        self,
        name,
        email,
        password,
        phone=None,
        address=None,
        website=None,
        description=None
    ):
        init_db()

        self.company_id = None
        self.name = name
        self.email = email
        self.password = password
        self.phone = phone
        self.address = address
        self.website = website
        self.description = description

        self.internships = []
        self.applicants = []

    def register(self):
        conn = None

        try:
            if not validate_name(self.name):
                return False

            if not validate_email(self.email):
                return False

            if not validate_password(self.password):
                return False

            conn = get_connection()
            cur = conn.cursor()

            email = self.email.strip().lower()

            cur.execute(
                "SELECT company_id FROM companies WHERE lower(email)=?",
                (email,)
            )

            if cur.fetchone():
                return False

            cur.execute("""
                INSERT INTO companies
                (name, email, password, phone, address, website, description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                self.name.strip(),
                email,
                hash_password(self.password),
                self.phone,
                self.address,
                self.website,
                self.description
            ))

            conn.commit()

            self.company_id = cur.lastrowid
            self.name = self.name.strip()
            self.email = email

            return True

        except Exception as error:
            print("Registration Error:", error)
            return False

        finally:
            if conn:
                conn.close()

    def email_exists(self, email):
        """Return True when a company account exists for this email."""
        if not email:
            return False
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT 1 FROM companies WHERE lower(email)=?",
                (email.strip().lower(),)
            )
            return cur.fetchone() is not None
        finally:
            conn.close()

    def login(self, email, password):
        conn = None

        try:
            if not email or not password:
                return False

            conn = get_connection()
            cur = conn.cursor()

            cur.execute(
                "SELECT * FROM companies WHERE email=?",
                (email.strip().lower(),)
            )

            row = cur.fetchone()

            if not row:
                return False

            stored_password = row["password"]

            # Support old plaintext passwords and upgrade them
            if stored_password == hash_password(password):
                pass
            elif stored_password == password:
                cur.execute(
                    "UPDATE companies SET password=? WHERE company_id=?",
                    (hash_password(password), row["company_id"])
                )
                conn.commit()
            else:
                return False

            self.company_id = row["company_id"]
            self.name = row["name"]
            self.email = row["email"]
            self.phone = row["phone"]
            self.address = row["address"]
            self.website = row["website"]
            self.description = row["description"]

            return True

        except Exception as error:
            print("Login Error:", error)
            return False

        finally:
            if conn:
                conn.close()

    def update_profile(
        self,
        name=None,
        phone=None,
        address=None,
        website=None,
        description=None
    ):
        if not self.company_id:
            return False

        fields = []
        values = []

        updates = [
            ("name", name),
            ("phone", phone),
            ("address", address),
            ("website", website),
            ("description", description)
        ]

        for column, value in updates:
            if value is not None:
                if column == "name" and len(value.strip()) < 3:
                    return False

                fields.append(f"{column}=?")
                values.append(value.strip() if isinstance(value, str) else value)

        if not fields:
            return False

        conn = None

        try:
            conn = get_connection()
            cur = conn.cursor()

            values.append(self.company_id)

            cur.execute(
                f"UPDATE companies SET {', '.join(fields)} WHERE company_id=?",
                values
            )

            conn.commit()
            updated = cur.rowcount > 0

            if updated:
                for column, value in updates:
                    if value is not None:
                        setattr(self, column, value.strip() if isinstance(value, str) else value)

            return updated

        except Exception as error:
            print("Profile Update Error:", error)
            return False

        finally:
            if conn:
                conn.close()

    def _ensure_company(self):
        if self.company_id:
            return True

        if self.register():
            return True

        return self.login(self.email, self.password)

    def post_internship(
        self,
        title,
        description,
        location=None,
        stipend=None,
        duration=None,
        deadline=None
    ):
        if not title or not title.strip():
            return False

        if not description or not description.strip():
            return False

        if not self._ensure_company():
            return False

        conn = None

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                INSERT INTO internships
                (company_id, title, description, location, stipend, duration, deadline)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                self.company_id,
                title.strip(),
                description.strip(),
                location,
                stipend,
                duration,
                deadline
            ))

            conn.commit()

            data = {
                "internship_id": cur.lastrowid,
                "title": title.strip(),
                "description": description.strip(),
                "location": location,
                "stipend": stipend,
                "duration": duration,
                "deadline": deadline,
                "status": "Pending"
            }

            self.internships.insert(0, data)

            return True

        except Exception as error:
            print("Post Internship Error:", error)
            return False

        finally:
            if conn:
                conn.close()

    def update_internship(
        self, internship_id, title, description,
        location=None, stipend=None, duration=None, deadline=None
    ):
        """Update only an internship owned by the currently logged-in company."""
        if not self.company_id or not str(internship_id).isdigit():
            return False
        if not title or len(title.strip()) < 3:
            return False
        if not description or len(description.strip()) < 10:
            return False

        conn = None
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                UPDATE internships
                SET title=?, description=?, location=?, stipend=?,
                    duration=?, deadline=?
                WHERE internship_id=? AND company_id=?
            """, (
                title.strip(), description.strip(),
                (location or "").strip() or None,
                (stipend or "").strip() or None,
                (duration or "").strip() or None,
                (deadline or "").strip() or None,
                int(internship_id), self.company_id
            ))
            conn.commit()
            return cur.rowcount > 0
        except Exception as error:
            print("Update Internship Error:", error)
            return False
        finally:
            if conn:
                conn.close()

    def get_company_internships(self):
        if not self.company_id:
            return []

        conn = None

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                SELECT *
                FROM internships
                WHERE company_id=?
                ORDER BY internship_id DESC
            """, (self.company_id,))

            self.internships = [dict(row) for row in cur.fetchall()]

            return self.internships

        except Exception as error:
            print("Get Internships Error:", error)
            return []

        finally:
            if conn:
                conn.close()

    def get_applicants(self):
        if not self.company_id:
            return []

        conn = None

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                SELECT
                    a.application_id,
                    a.status,
                    s.student_id,
                    s.name AS student_name,
                    s.email AS student_email,
                    i.internship_id,
                    i.title AS internship_title
                FROM applications a
                JOIN students s
                    ON s.student_id = a.student_id
                JOIN internships i
                    ON i.internship_id = a.internship_id
                WHERE i.company_id=?
                ORDER BY a.application_id DESC
            """, (self.company_id,))

            self.applicants = [dict(row) for row in cur.fetchall()]

            return self.applicants

        except Exception as error:
            print("Get Applicants Error:", error)
            return []

        finally:
            if conn:
                conn.close()

    def update_application_status(self, application_id, new_status):
        if not self.company_id or new_status not in VALID_STATUS:
            return False

        conn = None

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                UPDATE applications
                SET status=?
                WHERE application_id=?
                AND internship_id IN (
                    SELECT internship_id
                    FROM internships
                    WHERE company_id=?
                )
            """, (new_status, application_id, self.company_id))

            conn.commit()

            return cur.rowcount > 0

        except Exception as error:
            print("Application Status Error:", error)
            return False

        finally:
            if conn:
                conn.close()

