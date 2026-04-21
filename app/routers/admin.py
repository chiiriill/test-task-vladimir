from fastapi import APIRouter, Depends

from app.auth import get_password_hash
from app.config import settings, logger
from app.dao.accesses import LCTypesDAO, AccessesDAO, RightsDAO
from app.dao.deals import CourseDAO
from app.dao.teams import TeamsDAO, TeamsRefDAO
from app.dao.workers import WorkersDAO
from app.dependencies.admin import get_access
from app.responses.admin import STeamTableResponse, SSWorkerTableResponse
from app.responses.base import SIdNameResponse, SBaseResponse
from app.schemas.admin import STeamTable, SWorkerRegister, SWorkerTable, SWorkerUpdate
from app.schemas.base import SIdName

router = APIRouter(
    prefix='/admin',
    tags=['Админка'],
    include_in_schema=settings.is_dev
)


@router.get('/lc_types', name='Получить список типов ЛК')
async def get_lc_types(access: dict = Depends(get_access)) -> SIdNameResponse:
    lc_types = await LCTypesDAO.get_all()
    result = [SIdName.model_validate(l['LCTypes'].__dict__) for l in lc_types]
    return SIdNameResponse(result=result)


@router.get('/accesses', name='Получить список типов доступа')
async def get_accesses(access: dict = Depends(get_access)) -> SIdNameResponse:
    accesses = await AccessesDAO.get_all()
    result = [SIdName.model_validate(a['Accesses'].__dict__) for a in accesses]
    return SIdNameResponse(result=result)


@router.get('/rights', name='Получить список типов прав')
async def get_rights(access: dict = Depends(get_access)) -> SIdNameResponse:
    rights = await RightsDAO.get_all()
    result = [SIdName.model_validate(r['Rights'].__dict__) for r in rights]
    return SIdNameResponse(result=result)


@router.get('/team', name='Получить список команд')
async def get_team(access: dict = Depends(get_access)) -> STeamTableResponse:
    teams = await TeamsDAO.get_all()
    result = []
    for t in teams:
        t = dict(t)
        totalBalance = await WorkersDAO.get_total_balance(t['id'])
        t['balance'] = totalBalance.totalBalance if totalBalance.totalBalance else 0
        result.append(STeamTable.model_validate(t))
    return STeamTableResponse(result=result)


@router.post('/team/workers', name='Добавить юзера в команду')
async def add_team_workers(data: SWorkerRegister, access: dict = Depends(get_access)) -> SBaseResponse:
    logger.info(f'POST /admin/team/workers | {access["user"]} | {data.model_dump(exclude_none=True, exclude={"password"})}')
    if await WorkersDAO.get_one_or_none(name=data.name):
        return SBaseResponse(success=False, msg='Работник с таким именем уже существует')
    hashed_password = get_password_hash(data.password)
    if data.courseId is None:
        course = await CourseDAO.get_one_or_none(currency='RUB', isDefault=True)
        data.courseId = course.id if course else 1
    if data.courseIdPayout is None:
        course = await CourseDAO.get_one_or_none(currency='RUB', isDefaultPayout=True)
        data.courseIdPayout = course.id if course else 1
    result = await WorkersDAO.add(**data.model_dump(exclude={'password', 'percent'}), password=hashed_password)
    if data.percent is not None and data.rights == 1:
        await TeamsRefDAO.add(teamId=data.teamId, workerId=result["id"], percent=data.percent)
    return SBaseResponse(result=result['id'])


@router.get('/team/workers', name='Получить юзеров команды')
async def get_team_workers(teamId: int, access: dict = Depends(get_access)) -> SSWorkerTableResponse:
    logger.info(f'GET /admin/team/workers | {access["user"]} | teamId={teamId}')
    workers = await WorkersDAO.get_all_team(teamId)
    result = [SWorkerTable.model_validate(dict(w)) for w in workers]
    return SSWorkerTableResponse(result=result)


@router.put('/team/workers', name='Изменить юзера команды')
async def update_team_workers(data: SWorkerUpdate, access: dict = Depends(get_access)) -> SBaseResponse:
    logger.info(f'PUT /admin/team/workers | {access["user"]} | {data.model_dump(exclude_none=True, exclude={"password"})}')
    worker = await WorkersDAO.get_one_or_none(id=data.id)
    if not worker:
        return SBaseResponse(success=False, msg="Работник не найден")
    final_rights = data.rights if data.rights is not None else worker.rights
    if data.password:
        hashed_password = get_password_hash(data.password)
        await WorkersDAO.update(data.id, password=hashed_password, otp=None)
        data.password = None
    if data.inWork is False:
        await WorkersDAO.update(data.id, workStatus='nonactive')
    team_ref = await TeamsRefDAO.get_one_or_none(teamId=worker.teamId, workerId=worker.id)
    if final_rights == 1 and data.percent is not None:
        if team_ref:
            await TeamsRefDAO.update(id=team_ref.id, percent=data.percent)
        else:
            await TeamsRefDAO.add(teamId=worker.teamId, workerId=worker.id, percent=data.percent)
    elif final_rights != 1 and team_ref:
        await TeamsRefDAO.delete(teamId=worker.teamId, workerId=worker.id)
    update_payload = data.model_dump(exclude_none=True, exclude={'percent', 'payoutLimitToday', 'payinLimitToday'})
    if len(update_payload) == 1 and "id" in update_payload:
        return SBaseResponse(result=data.id)
    result = await WorkersDAO.update(**update_payload)
    return SBaseResponse(result=result['id'])
