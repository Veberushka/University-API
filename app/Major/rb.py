from pydantic import BaseModel,Field


class RBMajor(BaseModel):
    id: int|None=Field(default=None,description='ID Дисциплины')
    major_name: str|None=Field(default=None,description='Название Дисциплины')
    major_description: str|None=Field(default=None,description='Расшифрока дисциплины')

    def find_not_None(self):
        student_data=self.model_dump(exclude_none=True)
        return student_data
    
