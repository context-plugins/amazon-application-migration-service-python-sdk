from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationConfigurationReplicatedDisk(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="deviceName")
    """Replication Configuration replicated disk device name."""

    is_boot_disk: Optional[bool] = Field(default=UNSET, alias="isBootDisk")
    """Replication Configuration replicated disk boot disk."""

    staging_disk_type: Optional[str] = Field(default=UNSET, alias="stagingDiskType")
    """Replication Configuration replicated disk staging disk type."""

    iops: Optional[int] = UNSET
    """Replication Configuration replicated disk IOPs."""

    throughput: Optional[int] = UNSET
    """Replication Configuration replicated disk throughput."""


class ReplicationConfigurationReplicatedDiskDict(TypedDict):
    device_name: NotRequired[str]
    is_boot_disk: NotRequired[bool]
    staging_disk_type: NotRequired[str]
    iops: NotRequired[int]
    throughput: NotRequired[int]
