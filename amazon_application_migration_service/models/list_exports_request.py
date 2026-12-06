from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_exports_request_filters import ListExportsRequestFilters, ListExportsRequestFiltersDict


class ListExportsRequest(SdkBaseModel):
    filters: Optional[ListExportsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """List export request max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List export request next token."""


class ListExportsRequestDict(TypedDict):
    filters: NotRequired[ListExportsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
