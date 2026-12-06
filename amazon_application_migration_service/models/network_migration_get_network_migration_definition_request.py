from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NetworkMigrationGetNetworkMigrationDefinitionRequest(SdkBaseModel):
    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition to retrieve."""


class NetworkMigrationGetNetworkMigrationDefinitionRequestDict(TypedDict):
    network_migration_definition_id: str
