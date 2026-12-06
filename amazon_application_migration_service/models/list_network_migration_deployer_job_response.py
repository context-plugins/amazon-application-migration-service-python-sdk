from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_deployer_job_details import (
    NetworkMigrationDeployerJobDetails,
    NetworkMigrationDeployerJobDetailsDict,
)


class ListNetworkMigrationDeployerJobResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationDeployerJobDetails]] = UNSET
    """A list of deployer job details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationDeployerJobResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationDeployerJobDetailsDict]]
    next_token: NotRequired[str]
