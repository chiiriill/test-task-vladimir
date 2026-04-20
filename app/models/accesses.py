from app.database import Base
from sqlalchemy import Column, DateTime, Integer, String, Boolean, ForeignKey, Float, BigInteger


class Rights(Base):
    __tablename__ = 'rights'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)  # admin/worker


class LCTypes(Base):
    __tablename__ = 'lc_types'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)  # matcher/requisites


class Accesses(Base):
    __tablename__ = 'accesses'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)  # payin/payout
