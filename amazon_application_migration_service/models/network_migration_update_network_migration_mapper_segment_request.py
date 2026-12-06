from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest(SdkBaseModel):
    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    segment_id: str = Field(alias="segmentID")
    """The unique identifier of the segment to update."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """The updated scope tags for the segment."""


class NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict(TypedDict):
    network_migration_definition_id: str
    network_migration_execution_id: str
    segment_id: str
    scope_tags: NotRequired[dict[str, str]]
