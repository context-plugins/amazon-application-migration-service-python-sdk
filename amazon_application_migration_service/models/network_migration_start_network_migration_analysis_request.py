from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NetworkMigrationStartNetworkMigrationAnalysisRequest(SdkBaseModel):
    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution to analyze."""

    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""


class NetworkMigrationStartNetworkMigrationAnalysisRequestDict(TypedDict):
    network_migration_execution_id: str
    network_migration_definition_id: str
