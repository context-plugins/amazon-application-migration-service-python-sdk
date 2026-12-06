from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_applications_request_filters import ListApplicationsRequestFilters, ListApplicationsRequestFiltersDict


class ListApplicationsRequest(SdkBaseModel):
    filters: Optional[ListApplicationsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum results to return when listing applications."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request next token."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Applications list Account ID."""


class ListApplicationsRequestDict(TypedDict):
    filters: NotRequired[ListApplicationsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
