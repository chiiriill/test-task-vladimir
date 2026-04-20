from app.dao.base import BaseDAO
from app.models.accesses import Rights, Accesses, LCTypes


class RightsDAO(BaseDAO):
    model = Rights


class AccessesDAO(BaseDAO):
    model = Accesses


class LCTypesDAO(BaseDAO):
    model = LCTypes
