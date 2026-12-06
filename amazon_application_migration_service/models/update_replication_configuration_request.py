from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_configuration_replicated_disk import (
    ReplicationConfigurationReplicatedDisk,
    ReplicationConfigurationReplicatedDiskDict,
)
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class UpdateReplicationConfigurationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Update replication configuration Source Server ID request."""

    name: Optional[str] = UNSET
    """Update replication configuration name request."""

    staging_area_subnet_id: Optional[str] = Field(default=UNSET, alias="stagingAreaSubnetId")
    """Update replication configuration Staging Area subnet request."""

    associate_default_security_group: Optional[bool] = Field(default=UNSET, alias="associateDefaultSecurityGroup")
    """Update replication configuration associate default Application Migration Service Security group request."""

    replication_servers_security_groups_ids: Optional[list[str]] = Field(
        default=UNSET, alias="replicationServersSecurityGroupsIDs"
    )
    """Update replication configuration Replication Server Security Groups IDs request."""

    replication_server_instance_type: Optional[str] = Field(default=UNSET, alias="replicationServerInstanceType")
    """Update replication configuration Replication Server instance type request."""

    use_dedicated_replication_server: Optional[bool] = Field(default=UNSET, alias="useDedicatedReplicationServer")
    """Update replication configuration use dedicated Replication Server request."""

    default_large_staging_disk_type: Optional[str] = Field(default=UNSET, alias="defaultLargeStagingDiskType")
    """Update replication configuration use default large Staging Disk type request."""

    replicated_disks: Optional[list[ReplicationConfigurationReplicatedDisk]] = Field(
        default=UNSET, alias="replicatedDisks"
    )
    """Update replication configuration replicated disks request."""

    ebs_encryption: Optional[str] = Field(default=UNSET, alias="ebsEncryption")
    """Update replication configuration EBS encryption request."""

    ebs_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="ebsEncryptionKeyArn")
    """Update replication configuration EBS encryption key ARN request."""

    bandwidth_throttling: Optional[int] = Field(default=UNSET, alias="bandwidthThrottling")
    """Update replication configuration bandwidth throttling request."""

    data_plane_routing: Optional[str] = Field(default=UNSET, alias="dataPlaneRouting")
    """Update replication configuration data plane routing request."""

    create_public_ip: Optional[bool] = Field(default=UNSET, alias="createPublicIP")
    """Update replication configuration create Public IP request."""

    staging_area_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="stagingAreaTags")
    """Update replication configuration Staging Area Tags request."""

    use_fips_endpoint: Optional[bool] = Field(default=UNSET, alias="useFipsEndpoint")
    """Update replication configuration use Fips Endpoint."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Update replication configuration Account ID request."""

    internet_protocol: Optional[str] = Field(default=UNSET, alias="internetProtocol")
    """Update replication configuration internet protocol."""

    store_snapshot_on_local_zone: Optional[bool] = Field(default=UNSET, alias="storeSnapshotOnLocalZone")
    """Update replication configuration store snapshot on local zone."""

    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")


class UpdateReplicationConfigurationRequestDict(TypedDict):
    source_server_id: str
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
    account_id: NotRequired[str]
    internet_protocol: NotRequired[str]
    store_snapshot_on_local_zone: NotRequired[bool]
    storage_configuration: NotRequired[StorageConfigurationDict]
