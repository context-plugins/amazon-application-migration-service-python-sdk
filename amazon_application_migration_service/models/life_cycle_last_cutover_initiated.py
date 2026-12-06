from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifeCycleLastCutoverInitiated(SdkBaseModel):
    api_call_date_time: Optional[str] = Field(default=UNSET, alias="apiCallDateTime")
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """Lifecycle last Cutover initiated by Job ID."""


class LifeCycleLastCutoverInitiatedDict(TypedDict):
    api_call_date_time: NotRequired[str]
    job_id: NotRequired[str]
