from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_network_migration_mapping_update_construct import (
    StartNetworkMigrationMappingUpdateConstruct,
    StartNetworkMigrationMappingUpdateConstructDict,
)
from .start_network_migration_mapping_update_segment import (
    StartNetworkMigrationMappingUpdateSegment,
    StartNetworkMigrationMappingUpdateSegmentDict,
)


class NetworkMigrationStartNetworkMigrationMappingUpdateRequest(SdkBaseModel):
    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    constructs: Optional[list[StartNetworkMigrationMappingUpdateConstruct]] = UNSET
    """A list of construct updates to apply."""

    segments: Optional[list[StartNetworkMigrationMappingUpdateSegment]] = UNSET
    """A list of segment updates to apply."""


class NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict(TypedDict):
    network_migration_execution_id: str
    network_migration_definition_id: str
    constructs: NotRequired[list[StartNetworkMigrationMappingUpdateConstructDict]]
    segments: NotRequired[list[StartNetworkMigrationMappingUpdateSegmentDict]]
