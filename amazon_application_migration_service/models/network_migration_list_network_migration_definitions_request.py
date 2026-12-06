from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_network_migration_definitions_request_filters import (
    ListNetworkMigrationDefinitionsRequestFilters,
    ListNetworkMigrationDefinitionsRequestFiltersDict,
)


class NetworkMigrationListNetworkMigrationDefinitionsRequest(SdkBaseModel):
    filters: Optional[ListNetworkMigrationDefinitionsRequestFilters] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call."""


class NetworkMigrationListNetworkMigrationDefinitionsRequestDict(TypedDict):
    filters: NotRequired[ListNetworkMigrationDefinitionsRequestFiltersDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
