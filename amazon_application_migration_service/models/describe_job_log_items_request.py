from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeJobLogItemsRequest(SdkBaseModel):
    job_id: str = Field(alias="jobID")
    """Request to describe Job log job ID."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Request to describe Job log item maximum results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to describe Job log next token."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to describe Job log Account ID."""


class DescribeJobLogItemsRequestDict(TypedDict):
    job_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
