from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NetworkMigrationDeleteNetworkMigrationDefinitionRequest(SdkBaseModel):
    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition to delete."""


class NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict(TypedDict):
    network_migration_definition_id: str
