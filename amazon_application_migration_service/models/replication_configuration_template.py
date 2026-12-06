from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class ReplicationConfigurationTemplate(SdkBaseModel):
    replication_configuration_template_id: str = Field(alias="replicationConfigurationTemplateID")
    """Replication Configuration template ID."""

    arn: Optional[str] = UNSET
    """Replication Configuration template ARN."""

    staging_area_subnet_id: Optional[str] = Field(default=UNSET, alias="stagingAreaSubnetId")
    """Replication Configuration template Staging Area subnet ID."""

    associate_default_security_group: Optional[bool] = Field(default=UNSET, alias="associateDefaultSecurityGroup")
    """Replication Configuration template associate default Application Migration Service Security group."""

    replication_servers_security_groups_ids: Optional[list[str]] = Field(
        default=UNSET, alias="replicationServersSecurityGroupsIDs"
    )
    """Replication Configuration template server Security Groups IDs."""

    replication_server_instance_type: Optional[str] = Field(default=UNSET, alias="replicationServerInstanceType")
    """Replication Configuration template server instance type."""

    use_dedicated_replication_server: Optional[bool] = Field(default=UNSET, alias="useDedicatedReplicationServer")
    """Replication Configuration template use Dedicated Replication Server."""

    default_large_staging_disk_type: Optional[str] = Field(default=UNSET, alias="defaultLargeStagingDiskType")
    """Replication Configuration template use default large Staging Disk type."""

    ebs_encryption: Optional[str] = Field(default=UNSET, alias="ebsEncryption")
    """Replication Configuration template EBS encryption."""

    ebs_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="ebsEncryptionKeyArn")
    """Replication Configuration template EBS encryption key ARN."""

    bandwidth_throttling: Optional[int] = Field(default=UNSET, alias="bandwidthThrottling")
    """Replication Configuration template bandwidth throttling."""

    data_plane_routing: Optional[str] = Field(default=UNSET, alias="dataPlaneRouting")
    """Replication Configuration template data plane routing."""

    create_public_ip: Optional[bool] = Field(default=UNSET, alias="createPublicIP")
    """Replication Configuration template create Public IP."""

    staging_area_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="stagingAreaTags")
    """Replication Configuration template Staging Area Tags."""

    use_fips_endpoint: Optional[bool] = Field(default=UNSET, alias="useFipsEndpoint")
    """Replication Configuration template use Fips Endpoint."""

    tags: Optional[dict[str, str]] = UNSET
    """Replication Configuration template Tags."""

    internet_protocol: Optional[str] = Field(default=UNSET, alias="internetProtocol")
    """Replication Configuration template internet protocol."""

    store_snapshot_on_local_zone: Optional[bool] = Field(default=UNSET, alias="storeSnapshotOnLocalZone")
    """Replication Configuration template store snapshot on local zone."""

    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")


class ReplicationConfigurationTemplateDict(TypedDict):
    replication_configuration_template_id: str
    arn: NotRequired[str]
    staging_area_subnet_id: NotRequired[str]
    associate_default_security_group: NotRequired[bool]
    replication_servers_security_groups_ids: NotRequired[list[str]]
    replication_server_instance_type: NotRequired[str]
    use_dedicated_replication_server: NotRequired[bool]
    default_large_staging_disk_type: NotRequired[str]
    ebs_encryption: NotRequired[str]
    ebs_encryption_key_arn: NotRequired[str]
    bandwidth_throttling: NotRequired[int]
    data_plane_routing: NotRequired[str]
    create_public_ip: NotRequired[bool]
    staging_area_tags: NotRequired[dict[str, str]]
    use_fips_endpoint: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    internet_protocol: NotRequired[str]
    store_snapshot_on_local_zone: NotRequired[bool]
    storage_configuration: NotRequired[StorageConfigurationDict]
