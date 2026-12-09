from utils.validators import (
    validate_name,
    validate_email,
    validate_password,
    validate_deadline,
    validate_stipend,
    validate_internship,
)


def test_name_validation():
    assert validate_name("Nexus Technologies")
    assert not validate_name("12345")
    assert not validate_name("")


def test_email_validation():
    assert validate_email("student@example.com")
    assert not validate_email("studentexample.com")


def test_password_validation():
    assert validate_password("Student@123")
    assert not validate_password("12345")
    assert not validate_password("passwordonly")


def test_stipend_validation():
    assert validate_stipend("15000")[0]
    assert not validate_stipend("-500")[0]
    assert validate_stipend("Negotiable")[0]


def test_internship_required_fields():
    assert not validate_internship("", "A detailed description", "", "")[0]
    assert not validate_internship("Python Intern", "short", "", "")[0]
