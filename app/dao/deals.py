from sqlalchemy import insert
from sqlalchemy.exc import IntegrityError

from app.config import logger
from app.dao.base import BaseDAO
from app.database import async_session_maker
from app.models.deals import Deals, DealsRef, Course


class DealsDAO(BaseDAO):
    model = Deals

    @classmethod
    async def add(cls, **data):
        async with async_session_maker() as session:
            try:
                query = insert(cls.model).values(**data).returning(cls.model.innerId, cls.model.id)
                result = await session.execute(query)
                await session.commit()
                return result.mappings().one()
            except IntegrityError as e:
                logger.error(e)
                return False


class CourseDAO(BaseDAO):
    model = Course


class DealsRefDAO(BaseDAO):
    model = DealsRef
