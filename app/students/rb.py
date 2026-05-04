from pydantic import BaseModel,EmailStr,Field
from datetime import date
from app.data_for_backend import Major

class RBStudent (BaseModel):

    id:int|None=Field(default=None,description='ID студента')
    phone_number:str|None=Field(default=None,description='Номер телефона в международном формате, начинающийся с + ')
    first_name:str|None=Field(default=None,description='Имя студента')
    last_name:str|None=Field(default=None,description='Фамилия студента')
    date_of_birth:date|None=Field(default=None,description='День рождения студента в формате ГГГГ-ММ-ДД')
    email:EmailStr|None=Field(default=None,description='Электроная почта студента')
    address:str|None=Field(default=None,max_length=200,description='Адрес студента')
    enrollment_year:int|None=Field(default=None,description='Год поступления студента')
    major:Major|None=Field(default=None,description='Специальность студента')
    course:int|None=Field(default=None,description='Курс студента, в Университете существует 6 курсов')
    special_notes:str|None=Field(default=None)

    def find_not_None(self):
        student_data= self.model_dump(exclude_none=True)
        return student_data
    