from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_connectors_request_filters import ListConnectorsRequestFilters, ListConnectorsRequestFiltersDict


class ListConnectorsRequest(SdkBaseModel):
    filters: Optional[ListConnectorsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """List Connectors Request max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List Connectors Request next token."""


class ListConnectorsRequestDict(TypedDict):
    filters: NotRequired[ListConnectorsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
