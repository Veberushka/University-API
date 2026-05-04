from app.Major.model import Major
from app.dao.Base_dao import BaseDAO

class MajorDao(BaseDAO):
    model=Major

    @classmethod
    async def find_Major(cls,**filter):
        Major = await cls.get_all(**filter)
        if not Major:
            return None
        return Major[0].to_dict()
    