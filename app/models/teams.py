from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Boolean, Float, ForeignKey, UniqueConstraint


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
    __table_args__ = (
        UniqueConstraint('teamId', 'workers', name='uc_team_refs_workers_teams'),
    )

    id = Column(Integer, primary_key=True)
    teamId = Column(ForeignKey('teams.id'))
    workerId = Column(ForeignKey('workers.id'))
    percent = Column(Float)
