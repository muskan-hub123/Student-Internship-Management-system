import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.database import Database

db = Database()

# Add sample student
db.cursor.execute(
    """
    INSERT OR IGNORE INTO students (name, email, password)
    VALUES (?, ?, ?)
    """,
    ("Test Student", "student@test.com", "123")
)

# Add sample company
db.cursor.execute(
    """
    INSERT OR IGNORE INTO companies (name, email, password)
    VALUES (?, ?, ?)
    """,
    ("Test Company", "company@test.com", "123")
)

db.connection.commit()

# Get student ID
db.cursor.execute(
    "SELECT student_id FROM students WHERE email = ?",
    ("student@test.com",)
)
student_id = db.cursor.fetchone()[0]

# Get company ID
db.cursor.execute(
    "SELECT company_id FROM companies WHERE email = ?",
    ("company@test.com",)
)
company_id = db.cursor.fetchone()[0]

# Add sample internship if it does not exist
db.cursor.execute(
    """
    SELECT internship_id FROM internships
    WHERE company_id = ? AND title = ?
    """,
    (company_id, "Python Intern")
)

internship = db.cursor.fetchone()

if internship:
    internship_id = internship[0]
else:
    db.cursor.execute(
        """
        INSERT INTO internships
        (company_id, title, description, status)
        VALUES (?, ?, ?, ?)
        """,
        (
            company_id,
            "Python Intern",
            "Sample internship for dashboard testing",
            "Pending"
        )
    )
    db.connection.commit()
    internship_id = db.cursor.lastrowid

# Add sample application if it does not exist
db.cursor.execute(
    """
    SELECT application_id FROM applications
    WHERE student_id = ? AND internship_id = ?
    """,
    (student_id, internship_id)
)

if not db.cursor.fetchone():
    db.cursor.execute(
        """
        INSERT INTO applications
        (student_id, internship_id, status)
        VALUES (?, ?, ?)
        """,
        (student_id, internship_id, "Pending")
    )

db.connection.commit()
db.close_connection()

print("Sample data added successfully!")
