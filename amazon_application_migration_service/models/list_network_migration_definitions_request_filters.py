from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListNetworkMigrationDefinitionsRequestFilters(SdkBaseModel):
    network_migration_definition_ids: Optional[list[str]] = Field(default=UNSET, alias="networkMigrationDefinitionIDs")
    """A list of definition IDs to filter by."""


class ListNetworkMigrationDefinitionsRequestFiltersDict(TypedDict):
    network_migration_definition_ids: NotRequired[list[str]]
