from pydantic import Field
from typing import Optional, Union, List

from app.schemas.base import  *


class SBaseResponse(BaseModel):
    success: bool = True
    result: Optional[Union[str, int, bool, float]] = Field(default=None)
    msg: Optional[str] = Field(default=None)


class SIdNameResponse(SBaseResponse):
    result: Optional[List[SIdName]] = Field(default=None)
