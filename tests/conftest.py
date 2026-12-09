import pytest
import database.database as database


@pytest.fixture(autouse=True)
def isolated_test_database(tmp_path, monkeypatch):
    test_db_path = tmp_path / "test_internship.db"
    monkeypatch.setattr(database, "DB_PATH", test_db_path)
    database.init_db()
