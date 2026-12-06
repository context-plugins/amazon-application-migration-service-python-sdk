from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_configuration_replicated_disk import (
    ReplicationConfigurationReplicatedDisk,
    ReplicationConfigurationReplicatedDiskDict,
)
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class ReplicationConfiguration(SdkBaseModel):
    source_server_id: Optional[str] = Field(default=UNSET, alias="sourceServerID")
    """Replication Configuration Source Server ID."""

    name: Optional[str] = UNSET
    """Replication Configuration name."""

    staging_area_subnet_id: Optional[str] = Field(default=UNSET, alias="stagingAreaSubnetId")
    """Replication Configuration Staging Area subnet ID."""

    associate_default_security_group: Optional[bool] = Field(default=UNSET, alias="associateDefaultSecurityGroup")
    """Replication Configuration associate default Application Migration Service Security Group."""

    replication_servers_security_groups_ids: Optional[list[str]] = Field(
        default=UNSET, alias="replicationServersSecurityGroupsIDs"
    )
    """Replication Configuration Replication Server Security Group IDs."""

    replication_server_instance_type: Optional[str] = Field(default=UNSET, alias="replicationServerInstanceType")
    """Replication Configuration Replication Server instance type."""

    use_dedicated_replication_server: Optional[bool] = Field(default=UNSET, alias="useDedicatedReplicationServer")
    """Replication Configuration use Dedicated Replication Server."""

    default_large_staging_disk_type: Optional[str] = Field(default=UNSET, alias="defaultLargeStagingDiskType")
    """Replication Configuration use default large Staging Disks."""

    replicated_disks: Optional[list[ReplicationConfigurationReplicatedDisk]] = Field(
        default=UNSET, alias="replicatedDisks"
    )
    """Replication Configuration replicated disks."""

    ebs_encryption: Optional[str] = Field(default=UNSET, alias="ebsEncryption")
    """Replication Configuration EBS encryption."""

    ebs_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="ebsEncryptionKeyArn")
    """Replication Configuration EBS encryption key ARN."""

    bandwidth_throttling: Optional[int] = Field(default=UNSET, alias="bandwidthThrottling")
    """Replication Configuration set bandwidth throttling."""

    data_plane_routing: Optional[str] = Field(default=UNSET, alias="dataPlaneRouting")
    """Replication Configuration data plane routing."""

    create_public_ip: Optional[bool] = Field(default=UNSET, alias="createPublicIP")
    """Replication Configuration create Public IP."""

    staging_area_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="stagingAreaTags")
    """Replication Configuration Staging Area tags."""

    use_fips_endpoint: Optional[bool] = Field(default=UNSET, alias="useFipsEndpoint")
    """Replication Configuration use Fips Endpoint."""

    internet_protocol: Optional[str] = Field(default=UNSET, alias="internetProtocol")
    """Replication Configuration internet protocol."""

    store_snapshot_on_local_zone: Optional[bool] = Field(default=UNSET, alias="storeSnapshotOnLocalZone")
    """Replication Configuration store snapshot on local zone."""

    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")


class ReplicationConfigurationDict(TypedDict):
    source_server_id: NotRequired[str]
    name: NotRequired[str]
    staging_area_subnet_id: NotRequired[str]
    associate_default_security_group: NotRequired[bool]
    replication_servers_security_groups_ids: NotRequired[list[str]]
    replication_server_instance_type: NotRequired[str]
    use_dedicated_replication_server: NotRequired[bool]
    default_large_staging_disk_type: NotRequired[str]
    replicated_disks: NotRequired[list[ReplicationConfigurationReplicatedDiskDict]]
    ebs_encryption: NotRequired[str]
    ebs_encryption_key_arn: NotRequired[str]
    bandwidth_throttling: NotRequired[int]
    data_plane_routing: NotRequired[str]
    create_public_ip: NotRequired[bool]
    staging_area_tags: NotRequired[dict[str, str]]
    use_fips_endpoint: NotRequired[bool]
    internet_protocol: NotRequired[str]
    store_snapshot_on_local_zone: NotRequired[bool]
    storage_configuration: NotRequired[StorageConfigurationDict]
