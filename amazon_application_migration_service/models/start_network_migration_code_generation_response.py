from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartNetworkMigrationCodeGenerationResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the code generation job that was started."""


class StartNetworkMigrationCodeGenerationResponseDict(TypedDict):
    job_id: NotRequired[str]
