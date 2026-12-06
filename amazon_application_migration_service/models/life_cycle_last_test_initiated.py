from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifeCycleLastTestInitiated(SdkBaseModel):
    api_call_date_time: Optional[str] = Field(default=UNSET, alias="apiCallDateTime")
    """Lifecycle last Test initiated API call date and time."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """Lifecycle last Test initiated Job ID."""


class LifeCycleLastTestInitiatedDict(TypedDict):
    api_call_date_time: NotRequired[str]
    job_id: NotRequired[str]
