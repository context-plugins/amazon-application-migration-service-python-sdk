from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest(SdkBaseModel):
    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    segment_id: str = Field(alias="segmentID")
    """The unique identifier of the mapper segment."""

    construct_id: str = Field(alias="constructID")
    """The unique identifier of the construct within the segment."""


class NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict(TypedDict):
    network_migration_definition_id: str
    network_migration_execution_id: str
    segment_id: str
    construct_id: str
