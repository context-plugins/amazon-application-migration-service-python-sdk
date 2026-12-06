from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListNetworkMigrationExecutionRequestFilters(SdkBaseModel):
    network_migration_execution_ids: Optional[list[str]] = Field(default=UNSET, alias="networkMigrationExecutionIDs")
    """A list of execution IDs to filter by."""

    network_migration_execution_statuses: Optional[list[str]] = Field(
        default=UNSET, alias="networkMigrationExecutionStatuses"
    )
    """A list of execution statuses to filter by."""


class ListNetworkMigrationExecutionRequestFiltersDict(TypedDict):
    network_migration_execution_ids: NotRequired[list[str]]
    network_migration_execution_statuses: NotRequired[list[str]]
