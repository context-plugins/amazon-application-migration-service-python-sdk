from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationExecution(SdkBaseModel):
    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition used by this execution."""

    network_migration_execution_id: Optional[str] = Field(default=UNSET, alias="networkMigrationExecutionID")
    """The unique identifier of the execution."""

    status: Optional[str] = UNSET
    """The current status of the execution."""

    stage: Optional[str] = UNSET
    """The current stage of the execution in the migration workflow."""

    activity: Optional[str] = UNSET
    """The current activity being performed in the execution."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the execution was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the execution was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to the execution."""


class NetworkMigrationExecutionDict(TypedDict):
    network_migration_definition_id: NotRequired[str]
    network_migration_execution_id: NotRequired[str]
    status: NotRequired[str]
    stage: NotRequired[str]
    activity: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    tags: NotRequired[dict[str, str]]
