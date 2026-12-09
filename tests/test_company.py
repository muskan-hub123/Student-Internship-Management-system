import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from models.company import Company

def test_company_registration():
    company = Company("Nexus Technologies", "nexus@gmail.com", "Nexus@123")
    assert company.name == "Nexus Technologies"
    assert company.email == "nexus@gmail.com"
    assert company.register() is True

def test_company_login():
    company = Company("Nexus Technologies", "nexus@gmail.com", "Nexus@123")
    assert company.register() is True
    assert company.login("nexus@gmail.com", "Nexus@123") is True
    assert company.login("wrong@gmail.com", "Nexus@123") is False

def test_post_internship():
    company = Company("Nexus Technologies", "nexus@gmail.com", "Nexus@123")
    assert company.post_internship("Python Intern", "Learn Python") is True
    assert len(company.internships) == 1
    assert company.internships[0]["title"] == "Python Intern"

def test_update_own_internship():
    company = Company("Nexus Technologies", "nexus@gmail.com", "Nexus@123")
    assert company.register() is True
    assert company.post_internship(
        "Python Intern", "Learn Python development"
    ) is True

    internship_id = company.get_company_internships()[0]["internship_id"]
    assert company.update_internship(
        internship_id,
        "Senior Python Intern",
        "Work on Python application development"
    ) is True

    updated = company.get_company_internships()[0]
    assert updated["title"] == "Senior Python Intern"

    another_company = Company(
        "Orbit Solutions", "orbit@gmail.com", "Orbit@123"
    )
    assert another_company.register() is True
    assert another_company.update_internship(
        internship_id,
        "Unauthorized Edit",
        "This should not update another company's internship"
    ) is False
