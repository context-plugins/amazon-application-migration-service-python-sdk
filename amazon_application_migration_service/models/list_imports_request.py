from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_imports_request_filters import ListImportsRequestFilters, ListImportsRequestFiltersDict


class ListImportsRequest(SdkBaseModel):
    filters: Optional[ListImportsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """List imports request max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List imports request next token."""


class ListImportsRequestDict(TypedDict):
    filters: NotRequired[ListImportsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
