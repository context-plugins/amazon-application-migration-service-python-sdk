from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_execution import NetworkMigrationExecution, NetworkMigrationExecutionDict


class ListNetworkMigrationExecutionsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationExecution]] = UNSET
    """A list of network migration execution details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationExecutionsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationExecutionDict]]
    next_token: NotRequired[str]
