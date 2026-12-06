from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_log_event_data import JobLogEventData, JobLogEventDataDict


class JobLog(SdkBaseModel):
    log_date_time: Optional[str] = Field(default=UNSET, alias="logDateTime")
    """Job log event date and time."""

    event: Optional[str] = UNSET
    """Job log event."""

    event_data: Optional[JobLogEventData] = Field(default=UNSET, alias="eventData")


class JobLogDict(TypedDict):
    log_date_time: NotRequired[str]
    event: NotRequired[str]
    event_data: NotRequired[JobLogEventDataDict]
