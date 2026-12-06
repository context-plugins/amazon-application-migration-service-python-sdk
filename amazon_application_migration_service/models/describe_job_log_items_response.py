from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_log import JobLog, JobLogDict


class DescribeJobLogItemsResponse(SdkBaseModel):
    items: Optional[list[JobLog]] = UNSET
    """Request to describe Job log response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to describe Job log response next token."""


class DescribeJobLogItemsResponseDict(TypedDict):
    items: NotRequired[list[JobLogDict]]
    next_token: NotRequired[str]
