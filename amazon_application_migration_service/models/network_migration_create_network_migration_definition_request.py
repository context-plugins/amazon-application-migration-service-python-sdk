from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cidr_mapping import CidrMapping, CidrMappingDict
from .source_configuration import SourceConfiguration, SourceConfigurationDict
from .target_network import TargetNetwork, TargetNetworkDict
from .target_s3_configuration import TargetS3Configuration, TargetS3ConfigurationDict


class NetworkMigrationCreateNetworkMigrationDefinitionRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    name: str
    """The name of the network migration definition."""

    description: Optional[str] = UNSET
    """A description of the network migration definition."""

    source_configurations: Optional[list[SourceConfiguration]] = Field(default=UNSET, alias="sourceConfigurations")
    """A list of source configurations for the network migration."""

    target_s3_configuration: TargetS3Configuration = Field(alias="targetS3Configuration")
    target_network: TargetNetwork = Field(alias="targetNetwork")
    target_deployment: Optional[str] = Field(default=UNSET, alias="targetDeployment")
    """The target deployment configuration for the migrated network."""

    vpc_provisioning_strategy: Optional[str] = Field(default=UNSET, alias="vpcProvisioningStrategy")
    """Specifies whether to create new target VPCs or use existing ones. Set to CREATE_NEW to provision new target VPCs
    as part of the migration, or USE_EXISTING to migrate into existing VPCs in the target account."""

    cidr_mappings: Optional[list[CidrMapping]] = Field(default=UNSET, alias="cidrMappings")
    """A list of CIDR mappings that map original source CIDR ranges to updated target CIDR ranges. CIDR mappings can be
    provided only when vpcProvisioningStrategy is set to USE_EXISTING."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to assign to the network migration definition."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """Scope tags for the network migration definition to control access and organization."""


class NetworkMigrationCreateNetworkMigrationDefinitionRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    description: NotRequired[str]
    source_configurations: NotRequired[list[SourceConfigurationDict]]
    target_s3_configuration: TargetS3ConfigurationDict
    target_network: TargetNetworkDict
    target_deployment: NotRequired[str]
    vpc_provisioning_strategy: NotRequired[str]
    cidr_mappings: NotRequired[list[CidrMappingDict]]
    tags: NotRequired[dict[str, str]]
    scope_tags: NotRequired[dict[str, str]]
