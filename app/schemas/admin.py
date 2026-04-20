import datetime
from typing import Optional, Literal

from pydantic import BaseModel, Field


class STeamRegister(BaseModel):
    name: str
    ownerContact: str
    access: int
    deposit: float
    channelId: Optional[int] = Field(default=None)


class STeamTable(STeamRegister):
    id: int
    balance: float
    active: bool
    inWork: bool
    accessName: str
    registerDate: datetime.datetime


class SWorkerRegister(BaseModel):
    teamId: int
    name: str
    password: str
    lcType: Optional[int] = Field(description='"Тип кабинета" на макете', default=1)
    rights: int = Field(description='"Права" на макете')
    access: Optional[int] = Field(description='"Доступы" на макете', default=3)
    deposit: Optional[float] = Field(default=0)
    percent: Optional[float] = Field(default=None)
    courseId: Optional[int] = Field(default=None)
    courseIdPayout: Optional[int] = Field(default=None)


class SWorkerTable(BaseModel):
    id: int
    name: str
    rights: int
    rightName: str
    lcType: int
    lcTypeName: str
    access: int
    accessName: str
    balance: float
    deposit: float
    telegramId: Optional[str] = Field(default=None)
    inWork: bool
    comment: Optional[str] = Field(default='')
    reqsCount: int
    dealsLimit: Optional[int] = Field(default=None)
    percent: Optional[float] = Field(default=0)
    lastSeen: Optional[datetime.datetime] = Field(default=None)
    lastSeenPayout: Optional[datetime.datetime] = Field(default=None)
    workStatus: Optional[Literal['active', 'nonactive']] = Field(default=None)
    workStatusPayout: Optional[Literal['active', 'nonactive']] = Field(default=None)
    payoutLimit: Optional[float] = Field(default=None)
    payoutLimitToday: Optional[float] = Field(default=None)
    payinLimit: Optional[float] = Field(default=None)
    payinLimitToday: Optional[float] = Field(default=None)
    courseId: Optional[int] = Field(default=None)
    courseIdPayout: Optional[int] = Field(default=None)


class SWorkerUpdate(BaseModel):
    id: int
    password: Optional[str] = Field(default=None)
    lcType: Optional[int] = Field(default=None)
    rights: Optional[int] = Field(default=None)
    access: Optional[int] = Field(default=None)
    deposit: Optional[float] = Field(default=None)
    comment: Optional[str] = Field(default=None)
    reqsCount: Optional[int] = Field(default=None)
    dealsLimit: Optional[int] = Field(default=None)
    inWork: Optional[bool] = Field(default=None)
    telegramId: Optional[str] = Field(default=None)
    percent: Optional[float] = Field(default=None)
    payoutLimit: Optional[float] = Field(default=None)
    payoutLimitToday: Optional[float] = Field(default=None)
    payinLimit: Optional[float] = Field(default=None)
    payinLimitToday: Optional[float] = Field(default=None)
    courseId: Optional[int] = Field(default=None)
    courseIdPayout: Optional[int] = Field(default=None)
