from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartNetworkMigrationMappingUpdateResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the mapping update job that was started."""


class StartNetworkMigrationMappingUpdateResponseDict(TypedDict):
    job_id: NotRequired[str]
