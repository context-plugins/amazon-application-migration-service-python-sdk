from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class DescribeJobsResponse(SdkBaseModel):
    items: Optional[list[Job]] = UNSET
    """Request to describe Job log items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to describe Job response by next token."""


class DescribeJobsResponseDict(TypedDict):
    items: NotRequired[list[JobDict]]
    next_token: NotRequired[str]
