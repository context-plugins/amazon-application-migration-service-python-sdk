from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .last_known_check import LastKnownCheck, LastKnownCheckDict


class LaunchedInstance(SdkBaseModel):
    ec2_instance_id: Optional[str] = Field(default=UNSET, alias="ec2InstanceID")
    """Launched instance EC2 ID."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """Launched instance Job ID."""

    first_boot: Optional[str] = Field(default=UNSET, alias="firstBoot")
    """Launched instance first boot."""

    last_known_checks: Optional[list[LastKnownCheck]] = Field(default=UNSET, alias="lastKnownChecks")
    """Launched instance last known checks."""

    last_known_fsx_checks_status: Optional[str] = Field(default=UNSET, alias="lastKnownFsxChecksStatus")
    """Launched instance last known FSx checks status."""


class LaunchedInstanceDict(TypedDict):
    ec2_instance_id: NotRequired[str]
    job_id: NotRequired[str]
    first_boot: NotRequired[str]
    last_known_checks: NotRequired[list[LastKnownCheckDict]]
    last_known_fsx_checks_status: NotRequired[str]
