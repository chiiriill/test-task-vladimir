from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Boolean, ForeignKey, Float, BigInteger


class Workers(Base):
    __tablename__ = 'workers'

    id = Column(Integer, primary_key=True)
    teamId = Column(ForeignKey('teams.id'))
    rights = Column(ForeignKey('rights.id'))
    lcType = Column(ForeignKey('lc_types.id'))
    access = Column(ForeignKey('accesses.id'))
    telegramId = Column(String)
    name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    otp = Column(String)
    balance = Column(Float, default=0)
    holdBalance = Column(Float, default=0)
    workStatus = Column(String, default='nonactive')  # active, paused, nonactive
    workStatusPayout = Column(String, default='nonactive')  # active, paused, nonactive
    inWork = Column(Boolean, default=False)
    lastSeen = Column(DateTime)
    lastSeenPayout = Column(DateTime)
    comment = Column(String)
    deposit = Column(Float, default=0)
    reqsCount = Column(Integer, default=1)
    dealsLimit = Column(Integer, default=20)
    payoutLimit = Column(Float, default=100000)
    payoutLimitToday = Column(Float, default=0)
    payinLimit = Column(Float, default=100000)
    payinLimitToday = Column(Float, default=0)
    courseId = Column(ForeignKey('course.id'), server_default='1', default=1)
    courseIdPayout = Column(ForeignKey('course.id'), server_default='1', default=1)


class WorkerBalanceChanges(Base):
    __tablename__ = 'worker_balance_changes'

    id = Column(Integer, primary_key=True)
    userId = Column(ForeignKey('workers.id'))
    type = Column(String, nullable=False)
    operationId = Column(String, nullable=False)
    before = Column(Float, nullable=False)  # Баланс до списания/начисления
    delta = Column(Float, nullable=False)  # Сумма списания/начисления
    after = Column(Float, nullable=False)  # Баланс после списания/начисления
    registered = Column(DateTime, nullable=False)


class ReferralBalanceChanges(Base):
    __tablename__ = 'ref_balance_changes'

    id = Column(Integer, primary_key=True)
    userId = Column(ForeignKey('workers.id'))
    type = Column(String, nullable=False)
    operationId = Column(String, nullable=False)
    before = Column(Float, nullable=False)  # Баланс до списания/начисления
    delta = Column(Float, nullable=False)  # Сумма списания/начисления
    after = Column(Float, nullable=False)  # Баланс после списания/начисления
    registered = Column(DateTime, nullable=False)


class WorkersMethodsType(Base):
    __tablename__ = 'workers_methods_type'

    id = Column(Integer, primary_key=True)
    workerId = Column(ForeignKey('workers.id'))
    methodTypeId = Column(ForeignKey('method_types.id'))
    lowerLimit = Column(Float, default=0)
    upperLimit = Column(Float, default=0)
    commission = Column(Float, default=0)
    percentPrimary = Column(Float, default=0)
    percentSecondary = Column(Float, default=0)
    active = Column(Boolean, default=False)
    night = Column(Boolean, default=False)
    createdAt = Column(DateTime)
    updatedAt = Column(DateTime)


class WorkersCommissionsFilter(Base):
    __tablename__ = 'workers_commission_filter'

    id = Column(Integer, primary_key=True)
    workerId = Column(ForeignKey('workers.id'))
    methodTypeId = Column(ForeignKey('method_types.id'))
    methodNameId = Column(ForeignKey('method_names.id'))
    lowerLimit = Column(Float, default=0)
    upperLimit = Column(Float, default=0)
    active = Column(Boolean, default=False)
    createdAt = Column(DateTime)
    updatedAt = Column(DateTime)
