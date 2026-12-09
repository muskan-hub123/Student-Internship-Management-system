from models.student import Student


def test_student_registration_and_login():
    student = Student(
        name="Ayesha Khan",
        email="ayesha@example.com",
        password="Ayesha@123"
    )
    success, message = student.register()
    assert success is True
    assert message == "Registration successful!"

    logged_in_student = Student()
    assert logged_in_student.login("AYESHA@example.com", "Ayesha@123") is True
    assert logged_in_student.name == "Ayesha Khan"
    assert logged_in_student.login("ayesha@example.com", "Wrong@123") is False


def test_student_registration_validation():
    student = Student(
        name="12345",
        email="invalid-email",
        password="123"
    )
    success, message = student.register()
    assert success is False
    assert "name must contain" in message.lower()
