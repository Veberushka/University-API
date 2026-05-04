from sqlalchemy import select,update,delete
from sqlalchemy.orm import selectinload,joinedload
from sqlalchemy.exc import SQLAlchemyError
from database.postgresql import async_session_maker


class BaseDAO:
    model=None
    @classmethod
    async def get_all(cls,**filters):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filters)
            # запрос для получения данных  к одному joinedload
            if hasattr(cls.model,'major'):
                query =query.options(joinedload(cls.model.major))
            # запрос для получения данных  ко многим selectinload
            if hasattr(cls.model,'students'):
                query =query.options(selectinload(cls.model.students))
            data = await session.execute(query)
            return data.scalars().all()


    @classmethod
    async def add(cls,**values):
        async with async_session_maker() as session:
            try:
                async with session.begin():
                    new_data=cls.model(**values)
                    session.add(new_data)
                    return new_data
            except SQLAlchemyError as e:
                raise 
    
    @classmethod
    async def update(cls,filters,**values):
        async with async_session_maker() as session:
            try:
                async with session.begin():
                #Создание модели обновления для полей, которые подходят под определения фильтра,передются значения, которые нужно обновить
                    query=(update(cls.model).where(*[getattr(cls.model,key)== value for key, value in filters.items()])
                        .values(**values).execution_options(synchronize_session="fetch"))
                    result = await session.execute(query)
                    return result.rowcount
            except SQLAlchemyError as e:
                raise
                
    @classmethod
    async def delete(cls, delete_all: bool = False, **filter_by):
        if not delete_all and not filter_by:
            raise ValueError("Необходимо указать хотя бы один параметр для удаления.")

        async with async_session_maker() as session:
            try:
                async with session.begin():
                    if not delete_all:
                        query = delete(cls.model).filter_by(**filter_by)
                    else:
                        query = delete(cls.model)
                    result = await session.execute(query)
            except SQLAlchemyError as e:
                    raise 
            return result.rowcount
        