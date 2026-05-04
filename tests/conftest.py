import pytest
from datetime import date

"Фикстура с правильными данными"
@pytest.fixture
def valid_student_data():
    return{
        "id":"1",
        "phone_number": "+79001234567",
        "first_name": "Иван",
        "last_name": "Иванов",
        "date_of_birth": date(2000, 1, 1),  
        "email": "ivan@example.com",
        "address": "г. Москва, ул. Пушкина, д. 1",
        "enrollment_year": 2020,
        "major": "Математика",
        "course": 3,
        "special_notes": None
    }

"Фикстура с неправильными данными"
@pytest.fixture
def notvalid_student_data():
    return{
        "id":"Да",
        "phone_number": "+55545",
        "first_name": "Иван",
        "last_name": "Иванов",
        "date_of_birth": date(2000, 1, 1),  
        "email": "ivan@example.com",
        "address": "г. Москва, ул. Пушкина, д. 1",
        "enrollment_year": 2024,
        "major": "scientict",
        "course": 12,
        "special_notes": None
    }