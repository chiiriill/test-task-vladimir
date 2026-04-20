from app.dao.base import BaseDAO
from app.models.admins import Admins, AdminsSessions


class AdminsDAO(BaseDAO):
    model = Admins


class AdminsSessionsDAO(BaseDAO):
    model = AdminsSessions
