from passlib.context import CryptContext
from datetime import timedelta, datetime
from jose import jwt
from app.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    return pwd_context.hash(password)


def create_access_token(data: dict, expire: int = 720) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expire)
    to_encode.update({'exp': expire})
    encoded_jwt = jwt.encode(
        to_encode, settings.secret_key, settings.algorithm
    )
    return encoded_jwt
