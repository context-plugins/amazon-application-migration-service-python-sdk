from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_server_actions_request_filters import (
    SourceServerActionsRequestFilters,
    SourceServerActionsRequestFiltersDict,
)


class ListSourceServerActionsRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Source server ID."""

    filters: Optional[SourceServerActionsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum amount of items to return when listing source server post migration custom actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token to use when listing source server post migration custom actions."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID to return when listing source server post migration custom actions."""


class ListSourceServerActionsRequestDict(TypedDict):
    source_server_id: str
    filters: NotRequired[SourceServerActionsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
