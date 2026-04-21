from sqlalchemy import select, desc, func

from app.dao.base import BaseDAO
from app.database import async_session_maker
from app.models.accesses import LCTypes, Accesses, Rights
from app.models.teams import TeamsRef, Teams
from app.models.workers import Workers, WorkerBalanceChanges, ReferralBalanceChanges, WorkersMethodsType, WorkersCommissionsFilter


class WorkersDAO(BaseDAO):
    model = Workers

    @classmethod
    async def get_total_balance(cls, teamId):
        async with async_session_maker() as session:
            query = select(func.sum(Workers.balance).label('totalBalance')).where(Workers.teamId == teamId)
            result = await session.execute(query)
            return result.mappings().one()

    @classmethod
    async def get_all_team(cls, teamId):
        async with async_session_maker() as session:
            query = select(cls.model.id, cls.model.teamId, cls.model.rights, cls.model.lcType, cls.model.access,
                           cls.model.telegramId, cls.model.name, cls.model.balance, cls.model.inWork, cls.model.comment,
                           cls.model.deposit, cls.model.reqsCount, Rights.name.label('rightName'),
                           LCTypes.name.label('lcTypeName'), cls.model.lastSeen, cls.model.workStatus,
                           Accesses.name.label('accessName'), TeamsRef.percent, cls.model.payoutLimit,
                           cls.model.workStatusPayout,
                           cls.model.payoutLimitToday, cls.model.payinLimit, cls.model.payinLimitToday,
                           cls.model.lastSeenPayout,
                           cls.model.dealsLimit, cls.model.courseId, cls.model.courseIdPayout) \
                .select_from(cls.model) \
                .join(Teams, cls.model.teamId == Teams.id) \
                .join(Rights, cls.model.rights == Rights.id) \
                .join(LCTypes, cls.model.lcType == LCTypes.id) \
                .join(TeamsRef, (cls.model.teamId == TeamsRef.teamId) & (cls.model.id == TeamsRef.workerId), isouter=True) \
                .join(Accesses, cls.model.access == Accesses.id) \
                .where(cls.model.teamId == teamId) \
                .order_by(desc(cls.model.id))
            result = await session.execute(query)
            return result.mappings().all()


class WorkerBalanceChangesDAO(BaseDAO):
    model = WorkerBalanceChanges

    @classmethod
    async def get_download(cls, workerId=None, dateFrom=None, dateTo=None):
        async with async_session_maker() as session:
            query = select(WorkerBalanceChanges.id, WorkerBalanceChanges.userId, WorkerBalanceChanges.type,
                           WorkerBalanceChanges.operationId, WorkerBalanceChanges.before, WorkerBalanceChanges.delta,
                           WorkerBalanceChanges.after, WorkerBalanceChanges.registered)
            if workerId:
                query = query.where(WorkerBalanceChanges.userId == workerId)
            if dateFrom:
                query = query.where(WorkerBalanceChanges.registered >= dateFrom)
            if dateTo:
                query = query.where(WorkerBalanceChanges.registered <= dateTo)
            query = query.order_by(desc(WorkerBalanceChanges.id))
            result = await session.execute(query)
            return result.mappings().all()


class ReferralBalanceChangesDAO(BaseDAO):
    model = ReferralBalanceChanges

    @classmethod
    async def get_download(cls, workerId=None, dateFrom=None, dateTo=None):
        async with async_session_maker() as session:
            query = select(ReferralBalanceChanges.id, ReferralBalanceChanges.userId,
                           ReferralBalanceChanges.type, ReferralBalanceChanges.operationId,
                           ReferralBalanceChanges.before, ReferralBalanceChanges.delta, ReferralBalanceChanges.after,
                           ReferralBalanceChanges.registered)
            if workerId:
                query = query.where(ReferralBalanceChanges.userId == workerId)
            if dateFrom:
                query = query.where(ReferralBalanceChanges.registered >= dateFrom)
            if dateTo:
                query = query.where(ReferralBalanceChanges.registered <= dateTo)
            query = query.order_by(desc(ReferralBalanceChanges.id))
            result = await session.execute(query)
            return result.mappings().all()


class WorkersMethodsTypeDAO(BaseDAO):
    model = WorkersMethodsType


class WorkersCommissionsFilterDAO(BaseDAO):
    model = WorkersCommissionsFilter
