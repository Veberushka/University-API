from fastapi import APIRouter,Depends
from app.students.dao import StudentDAO
from app.students.rb import RBStudent

router = APIRouter(prefix='/students', tags=['Работа со студентами'])


@router.get("/", summary="Получить данные про студентов")
async def get_students(filters:RBStudent=Depends()) -> list[dict] | dict:
    rez = await StudentDAO.find_all_student(**filters.find_not_None())
    if rez is None:
        return {'message': f'Студенты с {filters} не найдены!'}
    return rez
