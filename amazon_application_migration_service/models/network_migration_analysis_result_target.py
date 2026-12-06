from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationAnalysisResultTarget(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcID")
    """The VPC ID of the target resource."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetID")
    """The subnet ID of the target resource."""


class NetworkMigrationAnalysisResultTargetDict(TypedDict):
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
