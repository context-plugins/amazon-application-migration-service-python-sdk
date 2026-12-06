from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_deployed_stack_details import (
    NetworkMigrationDeployedStackDetails,
    NetworkMigrationDeployedStackDetailsDict,
)


class ListNetworkMigrationDeployedStacksResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationDeployedStackDetails]] = UNSET
    """A list of deployed stack details including status and resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationDeployedStacksResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationDeployedStackDetailsDict]]
    next_token: NotRequired[str]
