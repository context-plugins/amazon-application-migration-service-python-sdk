from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_network_migration_code_generation_segments_filters import (
    ListNetworkMigrationCodeGenerationSegmentsFilters,
    ListNetworkMigrationCodeGenerationSegmentsFiltersDict,
)


class NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest(SdkBaseModel):
    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    filters: Optional[ListNetworkMigrationCodeGenerationSegmentsFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""


class NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict(TypedDict):
    network_migration_execution_id: str
    network_migration_definition_id: str
    filters: NotRequired[ListNetworkMigrationCodeGenerationSegmentsFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
