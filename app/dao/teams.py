from app.dao.base import BaseDAO
from app.models.teams import Teams, TeamsRef


class TeamsDAO(BaseDAO):
    model = Teams


class TeamsRefDAO(BaseDAO):
    model = TeamsRef
