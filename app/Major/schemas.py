from pydantic import BaseModel,EmailStr,Field

class Majors(BaseModel):
    major_name:str=Field(default=...,min_length=1,max_length=50,description='Название Дисциплины')
    major_description: str|None = Field(None, description="Описание дисциплины")

class Major_update(BaseModel):
    major_name:str|None=Field(None,min_length=1,max_length=50,description='Название Дисциплины')
    major_description: str|None = Field(None, description="Описание дисциплины")
    