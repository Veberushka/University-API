from fastapi import APIRouter,Depends
from app.Major.dao import MajorDao
from app.Major.rb import RBMajor
from app.Major.schemas import Majors,Major_update

router=APIRouter(prefix='/Major',tags= ['Работа с дисциплинами'])

@router.get('/',summary="Получить данные про дисциплину")
async def get_Major(filter:RBMajor=Depends())->dict:
    rez=await MajorDao.find_Major(**filter.find_not_None())
    if rez is None:
        return {'message': f'Студенты с {filter} не найдены'}
    return rez

@router.post('/',summary="Добавить дисциплину")
async def register_major(major:Majors) -> dict:
    check= await MajorDao.add(**major.dict())
    if check:
        return {'message':'Факультет успешно добавлен!/n', 'major':major}
    return {'message': f'Ошибка при добавлении факультета: {check}'}

@router.put('/',summary="Обновить информацию о дисциплине")
async def update_Major(major:Majors,major_update:Major_update)->dict:
    check=await MajorDao.update(major.dict(),**major_update.dict())
    if check:
        return {"message": "Информация о Дисциплине обновлена!", "major": major}
    else:
        return {"message": "Ошибка при обновлении информации о  дисциплине!"}
    
@router.delete('/',summary="Удалить информацию о дисциплине")
async def update_delete(all:bool,major:Majors)->dict:
    check=await MajorDao.delete(all,**major.dict())
    if check:
        return {"message": "Дисциплина удалена!", "major": major}
    else:
        return {"message": "Ошибка при удалении информации о  дисциплине!"}

