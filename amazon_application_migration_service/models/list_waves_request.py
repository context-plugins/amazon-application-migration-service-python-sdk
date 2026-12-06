from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_waves_request_filters import ListWavesRequestFilters, ListWavesRequestFiltersDict


class ListWavesRequest(SdkBaseModel):
    filters: Optional[ListWavesRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum results to return when listing waves."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request next token."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request account ID."""


class ListWavesRequestDict(TypedDict):
    filters: NotRequired[ListWavesRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
