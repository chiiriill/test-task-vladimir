import uuid

from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Boolean, ForeignKey, Float, UniqueConstraint


class Deals(Base):
    __tablename__ = 'deals'

    id = Column(Integer, primary_key=True)
    innerId = Column(String, unique=True, default=lambda: str(uuid.uuid4()))
    workerId = Column(Integer, nullable=False)
    requisiteId = Column(Integer)
    ordered = Column(Boolean, default=False)
    methodTypeId = Column(ForeignKey('method_types.id'))
    methodNameId = Column(ForeignKey('method_names.id'))
    amount = Column(Float, nullable=False)
    workerAmount = Column(Float, default=0)
    refAmount = Column(Float, default=0)
    course = Column(Float, default=0)
    courseWorker = Column(Float, default=0)
    status = Column(String)
    approved = Column(Boolean, default=False)
    createdAt = Column(DateTime, nullable=False)
    closedAt = Column(DateTime)
    updatedAt = Column(DateTime)
    oldAmount = Column(Float)
    counted = Column(Boolean, default=True)
    receipt = Column(String)


class DealsRef(Base):
    __tablename__ = 'deals_ref'
    __table_args__ = (
        UniqueConstraint('dealId', 'workerId', name='uc_deals_ref_deals_workers'),
    )

    id = Column(Integer, primary_key=True)
    dealId = Column(ForeignKey('deals.id'))
    workerId = Column(ForeignKey('workers.id'))
    percent = Column(Float, nullable=False, default=0)
    amount = Column(Float, nullable=False, default=0)


class Course(Base):
    __tablename__ = 'course'

    id = Column(Integer, primary_key=True)
    currency = Column(String)
    course = Column(Float)
    name = Column(String)
    isDefault = Column(Boolean, server_default='false', default=False)
    isDefaultPayout = Column(Boolean, server_default='false', default=False)
