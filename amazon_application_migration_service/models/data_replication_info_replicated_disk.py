from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataReplicationInfoReplicatedDisk(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="deviceName")
    """Request to query device name."""

    total_storage_bytes: Optional[int] = Field(default=UNSET, alias="totalStorageBytes")
    """Request to query total amount of data replicated in bytes."""

    replicated_storage_bytes: Optional[int] = Field(default=UNSET, alias="replicatedStorageBytes")
    """Request to query amount of data replicated in bytes."""

    rescanned_storage_bytes: Optional[int] = Field(default=UNSET, alias="rescannedStorageBytes")
    """Request to query amount of data rescanned in bytes."""

    backlogged_storage_bytes: Optional[int] = Field(default=UNSET, alias="backloggedStorageBytes")
    """Request to query data replication backlog size in bytes."""


class DataReplicationInfoReplicatedDiskDict(TypedDict):
    device_name: NotRequired[str]
    total_storage_bytes: NotRequired[int]
    replicated_storage_bytes: NotRequired[int]
    rescanned_storage_bytes: NotRequired[int]
    backlogged_storage_bytes: NotRequired[int]
