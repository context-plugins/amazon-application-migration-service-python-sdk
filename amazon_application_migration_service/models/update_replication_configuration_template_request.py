from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class UpdateReplicationConfigurationTemplateRequest(SdkBaseModel):
    replication_configuration_template_id: str = Field(alias="replicationConfigurationTemplateID")
    """Update replication configuration template template ID request."""

    arn: Optional[str] = UNSET
    """Update replication configuration template ARN request."""

    staging_area_subnet_id: Optional[str] = Field(default=UNSET, alias="stagingAreaSubnetId")
    """Update replication configuration template Staging Area subnet ID request."""

    associate_default_security_group: Optional[bool] = Field(default=UNSET, alias="associateDefaultSecurityGroup")
    """Update replication configuration template associate default Application Migration Service Security group
    request."""

    replication_servers_security_groups_ids: Optional[list[str]] = Field(
        default=UNSET, alias="replicationServersSecurityGroupsIDs"
    )
    """Update replication configuration template Replication Server Security groups IDs request."""

    replication_server_instance_type: Optional[str] = Field(default=UNSET, alias="replicationServerInstanceType")
    """Update replication configuration template Replication Server instance type request."""

    use_dedicated_replication_server: Optional[bool] = Field(default=UNSET, alias="useDedicatedReplicationServer")
    """Update replication configuration template use dedicated Replication Server request."""

    default_large_staging_disk_type: Optional[str] = Field(default=UNSET, alias="defaultLargeStagingDiskType")
    """Update replication configuration template use default large Staging Disk type request."""

    ebs_encryption: Optional[str] = Field(default=UNSET, alias="ebsEncryption")
    """Update replication configuration template EBS encryption request."""

    ebs_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="ebsEncryptionKeyArn")
    """Update replication configuration template EBS encryption key ARN request."""

    bandwidth_throttling: Optional[int] = Field(default=UNSET, alias="bandwidthThrottling")
    """Update replication configuration template bandwidth throttling request."""

    data_plane_routing: Optional[str] = Field(default=UNSET, alias="dataPlaneRouting")
    """Update replication configuration template data plane routing request."""

    create_public_ip: Optional[bool] = Field(default=UNSET, alias="createPublicIP")
    """Update replication configuration template create Public IP request."""

    staging_area_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="stagingAreaTags")
    """Update replication configuration template Staging Area Tags request."""

    use_fips_endpoint: Optional[bool] = Field(default=UNSET, alias="useFipsEndpoint")
    """Update replication configuration template use Fips Endpoint request."""

    internet_protocol: Optional[str] = Field(default=UNSET, alias="internetProtocol")
    """Update replication configuration template internet protocol request."""

    store_snapshot_on_local_zone: Optional[bool] = Field(default=UNSET, alias="storeSnapshotOnLocalZone")
    """Update replication configuration template store snapshot on local zone request."""

    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")


class UpdateReplicationConfigurationTemplateRequestDict(TypedDict):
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
    internet_protocol: NotRequired[str]
    store_snapshot_on_local_zone: NotRequired[bool]
    storage_configuration: NotRequired[StorageConfigurationDict]
