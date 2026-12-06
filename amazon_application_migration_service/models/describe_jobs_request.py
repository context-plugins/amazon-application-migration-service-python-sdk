from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_jobs_request_filters import DescribeJobsRequestFilters, DescribeJobsRequestFiltersDict


class DescribeJobsRequest(SdkBaseModel):
    filters: Optional[DescribeJobsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Request to describe job log items by max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to describe job log items by next token."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to describe job log items by Account ID."""


class DescribeJobsRequestDict(TypedDict):
    filters: NotRequired[DescribeJobsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
