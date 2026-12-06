from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_replication_error import DataReplicationError, DataReplicationErrorDict
from .data_replication_info_replicated_disk import (
    DataReplicationInfoReplicatedDisk,
    DataReplicationInfoReplicatedDiskDict,
)
from .data_replication_initiation import DataReplicationInitiation, DataReplicationInitiationDict


class DataReplicationInfo(SdkBaseModel):
    lag_duration: Optional[str] = Field(default=UNSET, alias="lagDuration")
    """Request to query data replication lag duration."""

    eta_date_time: Optional[str] = Field(default=UNSET, alias="etaDateTime")
    """Request to query the time when data replication will be complete."""

    replicated_disks: Optional[list[DataReplicationInfoReplicatedDisk]] = Field(default=UNSET, alias="replicatedDisks")
    """Request to query disks replicated."""

    data_replication_state: Optional[str] = Field(default=UNSET, alias="dataReplicationState")
    """Request to query the data replication state."""

    data_replication_initiation: Optional[DataReplicationInitiation] = Field(
        default=UNSET, alias="dataReplicationInitiation"
    )
    data_replication_error: Optional[DataReplicationError] = Field(default=UNSET, alias="dataReplicationError")
    last_snapshot_date_time: Optional[str] = Field(default=UNSET, alias="lastSnapshotDateTime")
    """Request to query data replication last snapshot time."""

    replicator_id: Optional[str] = Field(default=UNSET, alias="replicatorId")
    """Replication server instance ID."""


class DataReplicationInfoDict(TypedDict):
    lag_duration: NotRequired[str]
    eta_date_time: NotRequired[str]
    replicated_disks: NotRequired[list[DataReplicationInfoReplicatedDiskDict]]
    data_replication_state: NotRequired[str]
    data_replication_initiation: NotRequired[DataReplicationInitiationDict]
    data_replication_error: NotRequired[DataReplicationErrorDict]
    last_snapshot_date_time: NotRequired[str]
    replicator_id: NotRequired[str]
