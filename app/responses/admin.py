from typing import List, Optional

from pydantic import Field

from app.responses.base import SBaseResponse
from app.schemas.admin import STeamTable, SWorkerTable


class STeamTableResponse(SBaseResponse):
    result: Optional[List[STeamTable]] = Field(default=None)


class SSWorkerTableResponse(SBaseResponse):
    result: Optional[List[SWorkerTable]] = Field(default=None)
