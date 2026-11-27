import re
from database.database import get_connection, hash_password, init_db

VALID_STATUS = {"Pending", "Accepted", "Rejected"}
EMAIL_RE = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")

class Company:
    def __init__(self, name, email, password, phone=None, address=None, website=None, description=None):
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

    def register(self):
        try:
            if not self.name or len(self.name.strip()) < 3:
                return False
            if not self.email or not EMAIL_RE.match(self.email.strip()):
                return False
            if not self.password or len(str(self.password)) < 5:
                return False
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("SELECT company_id FROM companies WHERE email=?", (self.email.strip().lower(),))
            row = cur.fetchone()
            if row:
                self.company_id = row["company_id"]
                conn.close()
                return True
            cur.execute("INSERT INTO companies (name,email,password,phone,address,website,description) VALUES (?,?,?,?,?,?,?)", (self.name.strip(), self.email.strip().lower(), hash_password(self.password), self.phone, self.address, self.website, self.description))
            conn.commit()
            self.company_id = cur.lastrowid
            conn.close()
            return True
        except Exception as e:
            print(f"Register Error: {e}")
            return False

    def login(self, email, password):
        try:
            init_db()
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("SELECT * FROM companies WHERE email=?", (email.strip().lower(),))
            row = cur.fetchone()
            conn.close()
            if not row or row["password"] != hash_password(password):
                return False
            self.company_id = row["company_id"]
            self.name = row["name"]
            self.email = row["email"]
            return True
        except Exception:
            return False

    def update_profile(self, name=None, phone=None, address=None, website=None, description=None):
        if not self.company_id:
            self.register()
        fields, values = [], []
        for col, val in [("name", name), ("phone", phone), ("address", address), ("website", website), ("description", description)]:
            if val is not None:
                fields.append(f"{col}=?")
                values.append(val)
                setattr(self, col, val)
        if not fields:
            return False
        values.append(self.company_id)
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(f"UPDATE companies SET {', '.join(fields)} WHERE company_id=?", values)
        conn.commit()
        conn.close()
        return cur.rowcount > 0

    def post_internship(self, title, description, location=None, stipend=None, duration=None, deadline=None):
        try:
            if not title or not description:
                return False
            if not self.company_id:
                self.register()
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("INSERT INTO internships (company_id,title,description,location,stipend,duration,deadline) VALUES (?,?,?,?,?,?,?)", (self.company_id, title.strip(), description.strip(), location, stipend, duration, deadline))
            conn.commit()
            new_id = cur.lastrowid
            conn.close()
            data = {"internship_id": new_id, "title": title, "description": description, "location": location, "stipend": stipend, "duration": duration, "deadline": deadline}
            self.internships.append(data)
            return True
        except Exception as e:
            print(f"Post Internship Error: {e}")
            return False

    def get_company_internships(self):
        if not self.company_id:
            return []
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM internships WHERE company_id=? ORDER BY internship_id DESC", (self.company_id,))
        rows = [dict(r) for r in cur.fetchall()]
        conn.close()
        return rows

    def get_applicants(self):
        if not self.company_id:
            return []
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT a.application_id, a.status, s.student_id, s.name AS student_name, s.email AS student_email, i.internship_id, i.title AS internship_title FROM applications a JOIN students s ON s.student_id = a.student_id JOIN internships i ON i.internship_id = a.internship_id WHERE i.company_id = ?", (self.company_id,))
        rows = [dict(r) for r in cur.fetchall()]
        conn.close()
        return rows

    def update_application_status(self, application_id, new_status):
        if new_status not in VALID_STATUS:
            return False
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE applications SET status=? WHERE application_id=? AND internship_id IN (SELECT internship_id FROM internships WHERE company_id=?)", (new_status, application_id, self.company_id))
        conn.commit()
        conn.close()
        return cur.rowcount > 0

    def add_applicant(self, name, email):
        self.applicants.append({'name': name, 'email': email, 'status': 'Pending'})
