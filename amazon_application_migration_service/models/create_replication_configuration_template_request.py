from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class CreateReplicationConfigurationTemplateRequest(SdkBaseModel):
    staging_area_subnet_id: str = Field(alias="stagingAreaSubnetId")
    """Request to configure the Staging Area subnet ID during Replication Settings template creation."""

    associate_default_security_group: bool = Field(alias="associateDefaultSecurityGroup")
    """Request to associate the default Application Migration Service Security group with the Replication Settings
    template."""

    replication_servers_security_groups_ids: list[str] = Field(alias="replicationServersSecurityGroupsIDs")
    """Request to configure the Replication Server Security group ID during Replication Settings template creation."""

    replication_server_instance_type: str = Field(alias="replicationServerInstanceType")
    """Request to configure the Replication Server instance type during Replication Settings template creation."""

    use_dedicated_replication_server: bool = Field(alias="useDedicatedReplicationServer")
    """Request to use Dedicated Replication Servers during Replication Settings template creation."""

    default_large_staging_disk_type: str = Field(alias="defaultLargeStagingDiskType")
    """Request to configure the default large staging disk EBS volume type during Replication Settings template
    creation."""

    ebs_encryption: str = Field(alias="ebsEncryption")
    """Request to configure EBS encryption during Replication Settings template creation."""

    ebs_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="ebsEncryptionKeyArn")
    """Request to configure an EBS encryption key during Replication Settings template creation."""

    bandwidth_throttling: int = Field(alias="bandwidthThrottling")
    """Request to configure bandwidth throttling during Replication Settings template creation."""

    data_plane_routing: str = Field(alias="dataPlaneRouting")
    """Request to configure data plane routing during Replication Settings template creation."""

    create_public_ip: bool = Field(alias="createPublicIP")
    """Request to create Public IP during Replication Settings template creation."""

    staging_area_tags: dict[str, str] = Field(alias="stagingAreaTags")
    """Request to configure Staging Area tags during Replication Settings template creation."""

    use_fips_endpoint: Optional[bool] = Field(default=UNSET, alias="useFipsEndpoint")
    """Request to use Fips Endpoint during Replication Settings template creation."""

    tags: Optional[dict[str, str]] = UNSET
    """Request to configure tags during Replication Settings template creation."""

    internet_protocol: Optional[str] = Field(default=UNSET, alias="internetProtocol")
    """Request to configure the internet protocol to IPv4 or IPv6."""

    store_snapshot_on_local_zone: Optional[bool] = Field(default=UNSET, alias="storeSnapshotOnLocalZone")
    """Request to store snapshot on local zone during Replication Settings template creation."""

    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")


class CreateReplicationConfigurationTemplateRequestDict(TypedDict):
    staging_area_subnet_id: str
    associate_default_security_group: bool
    replication_servers_security_groups_ids: list[str]
    replication_server_instance_type: str
    use_dedicated_replication_server: bool
    default_large_staging_disk_type: str
    ebs_encryption: str
    ebs_encryption_key_arn: NotRequired[str]
    bandwidth_throttling: int
    data_plane_routing: str
    create_public_ip: bool
    staging_area_tags: dict[str, str]
    use_fips_endpoint: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    internet_protocol: NotRequired[str]
    store_snapshot_on_local_zone: NotRequired[bool]
    storage_configuration: NotRequired[StorageConfigurationDict]
