import os

def test_project_files_exist():
    assert os.path.exists("main.py")
    assert os.path.exists("models/company.py")
    assert os.path.exists("gui/company_register.py")
    assert os.path.exists("gui/company_dashboard.py")
    assert os.path.exists(".github/workflows/ci-cd.yml")
