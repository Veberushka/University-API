import pytest
from datetime import datetime, date
from pydantic import ValidationError
from app.students.schemas import Students

class TestStudentsShema:
    "Тесты для Pydantic схем students"
    
    def test_valid_student_minimal(self,valid_student_data):
        student=Students(**valid_student_data)
        assert student.first_name == 'Иван'
        assert student.phone_number == "+79001234567"


    