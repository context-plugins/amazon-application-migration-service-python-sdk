from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_import_file_enrichments_filters import ListImportFileEnrichmentsFilters, ListImportFileEnrichmentsFiltersDict


class NetworkMigrationListImportFileEnrichmentsRequest(SdkBaseModel):
    filters: Optional[ListImportFileEnrichmentsFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""


class NetworkMigrationListImportFileEnrichmentsRequestDict(TypedDict):
    filters: NotRequired[ListImportFileEnrichmentsFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
