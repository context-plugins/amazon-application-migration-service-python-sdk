from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationDefinitionSummary(SdkBaseModel):
    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    name: Optional[str] = UNSET
    """The name of the network migration definition."""

    source_environment: Optional[str] = Field(default=UNSET, alias="sourceEnvironment")
    """The source environment configuration."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the network migration definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to the network migration definition."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """Scope tags for the network migration definition."""


class NetworkMigrationDefinitionSummaryDict(TypedDict):
    network_migration_definition_id: NotRequired[str]
    name: NotRequired[str]
    source_environment: NotRequired[str]
    arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    scope_tags: NotRequired[dict[str, str]]
