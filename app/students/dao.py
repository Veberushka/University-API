from app.students.model import Student
from app.dao.Base_dao import BaseDAO


class StudentDAO(BaseDAO):
    model=Student
    @classmethod
    async def find_all_student(cls,**filters):
        student=await cls.get_all(**filters)
        if not student:
            return None
        student= [s.to_dict()  for s in student]
        return student