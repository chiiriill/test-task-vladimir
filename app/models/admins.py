from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, ForeignKey


class Admins(Base):
    __tablename__ = 'admins'

    id = Column(Integer, primary_key=True)
    login = Column(String, nullable=False)
    password = Column(String, nullable=False)


class AdminsSessions(Base):
    __tablename__ = 'admins_sessions'

    id = Column(Integer, primary_key=True)
    userId = Column(ForeignKey('admins.id'))
    ip = Column(String)
    city = Column(String)
    device = Column(String)
    token = Column(String)
    createdAt = Column(DateTime, nullable=False)
    closedAt = Column(DateTime)
