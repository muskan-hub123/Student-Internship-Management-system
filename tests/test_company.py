import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from models.company import Company

def test_company_registration():
    company = Company("Nexus Technologies", "nexus@gmail.com", "12345")
    assert company.name == "Nexus Technologies"
    assert company.email == "nexus@gmail.com"
    assert company.register() is True

def test_company_login():
    company = Company("Nexus Technologies", "nexus@gmail.com", "12345")
    assert company.login("nexus@gmail.com", "12345") is True
    assert company.login("wrong@gmail.com", "12345") is False

def test_post_internship():
    company = Company("Nexus Technologies", "nexus@gmail.com", "12345")
    assert company.post_internship("Python Intern", "Learn Python") is True
    assert len(company.internships) == 1
    assert company.internships[0]["title"] == "Python Intern"
