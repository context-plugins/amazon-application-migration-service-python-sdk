from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeJobsRequestFilters(SdkBaseModel):
    job_ids: Optional[list[str]] = Field(default=UNSET, alias="jobIDs")
    """Request to describe Job log filters by job ID."""

    from_date: Optional[str] = Field(default=UNSET, alias="fromDate")
    """Request to describe Job log filters by date."""

    to_date: Optional[str] = Field(default=UNSET, alias="toDate")
    """Request to describe job log items by last date."""


class DescribeJobsRequestFiltersDict(TypedDict):
    job_ids: NotRequired[list[str]]
    from_date: NotRequired[str]
    to_date: NotRequired[str]
