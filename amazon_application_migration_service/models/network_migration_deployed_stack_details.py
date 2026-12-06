from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_failed_resource_details import (
    NetworkMigrationFailedResourceDetails,
    NetworkMigrationFailedResourceDetailsDict,
)


class NetworkMigrationDeployedStackDetails(SdkBaseModel):
    status: Optional[str] = UNSET
    """The current status of the deployed stack."""

    stack_physical_id: Optional[str] = Field(default=UNSET, alias="stackPhysicalID")
    """The physical ID of the CloudFormation stack."""

    stack_logical_id: Optional[str] = Field(default=UNSET, alias="stackLogicalID")
    """The logical ID of the stack."""

    segment_id: Optional[str] = Field(default=UNSET, alias="segmentID")
    """The ID of the segment that this stack was deployed for."""

    target_account: Optional[str] = Field(default=UNSET, alias="targetAccount")
    """The target AWS account where the stack was deployed."""

    failed_resources: Optional[list[NetworkMigrationFailedResourceDetails]] = Field(
        default=UNSET, alias="failedResources"
    )
    """A list of resources that failed to deploy."""


class NetworkMigrationDeployedStackDetailsDict(TypedDict):
    status: NotRequired[str]
    stack_physical_id: NotRequired[str]
    stack_logical_id: NotRequired[str]
    segment_id: NotRequired[str]
    target_account: NotRequired[str]
    failed_resources: NotRequired[list[NetworkMigrationFailedResourceDetailsDict]]
