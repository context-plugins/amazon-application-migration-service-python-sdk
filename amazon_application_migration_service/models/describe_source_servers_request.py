from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_source_servers_request_filters import (
    DescribeSourceServersRequestFilters,
    DescribeSourceServersRequestFiltersDict,
)


class DescribeSourceServersRequest(SdkBaseModel):
    filters: Optional[DescribeSourceServersRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Request to filter Source Servers list by maximum results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to filter Source Servers list by next token."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to filter Source Servers list by Account ID."""


class DescribeSourceServersRequestDict(TypedDict):
    filters: NotRequired[DescribeSourceServersRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
