from datetime import datetime
from fastapi import Request, HTTPException, status, Depends
from jose import jwt, JWTError
from app.config import settings
from app.dao.admins import AdminsSessionsDAO


def get_token(request: Request):
    admin_token = request.headers.get('Authorization')
    if not admin_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Отсутствует токен!')
    return admin_token


async def get_access(token: str = Depends(get_token)):
    try:
        payload = jwt.decode(token, settings.secret_key, settings.algorithm)
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Неверный формат токена!')
    expire: str = payload.get('exp')
    if (not expire) or (int(expire) < datetime.utcnow().timestamp()):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Истек срок действия токена!')
    admin: str = payload.get('sub')
    if not admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Доступ запрещен!')
    if not await AdminsSessionsDAO.get_one_or_none(token=token):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Не авторизован!')
    return {'success': True, 'user': admin, 'token': token}
