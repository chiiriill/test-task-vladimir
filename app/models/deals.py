import uuid

from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Boolean, ForeignKey, Float, BigInteger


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


class Course(Base):
    __tablename__ = 'course'

    id = Column(Integer, primary_key=True)
    currency = Column(String)
    course = Column(Float)
    name = Column(String)
    isDefault = Column(Boolean, server_default='false', default=False)
    isDefaultPayout = Column(Boolean, server_default='false', default=False)
