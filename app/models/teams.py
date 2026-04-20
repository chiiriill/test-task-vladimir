from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Boolean, Float, ForeignKey, BigInteger


class Teams(Base):
    __tablename__ = 'teams'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    ownerContact = Column(String, nullable=False)
    deposit = Column(Float)
    access = Column(ForeignKey('accesses.id'))
    active = Column(Boolean, default=False)
    inWork = Column(Boolean, default=False)
    registerDate = Column(DateTime, nullable=False)
    channelId = Column(String)


class TeamsRef(Base):
    __tablename__ = 'teams_ref'

    id = Column(Integer, primary_key=True)
    teamId = Column(ForeignKey('teams.id'))
    percent = Column(Float)
