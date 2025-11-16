import pytest
from src.db.db_manager import DBManager

@pytest.fixture
def db():
    return DBManager()

def test_get_companies(db):
    result = db.get_companies_and_vacancies_count()
    assert isinstance(result, list)