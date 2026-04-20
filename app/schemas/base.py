from pydantic import BaseModel


class SId(BaseModel):
    id: int


class SName(BaseModel):
    name: str


class SIdName(SId, SName):
    ...
