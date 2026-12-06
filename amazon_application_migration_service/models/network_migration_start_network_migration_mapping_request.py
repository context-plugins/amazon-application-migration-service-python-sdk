from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationStartNetworkMigrationMappingRequest(SdkBaseModel):
    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    security_group_mapping_strategy: Optional[str] = Field(default=UNSET, alias="securityGroupMappingStrategy")
    """The security group mapping strategy to use."""


class NetworkMigrationStartNetworkMigrationMappingRequestDict(TypedDict):
    network_migration_execution_id: str
    network_migration_definition_id: str
    security_group_mapping_strategy: NotRequired[str]
