from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cidr_mapping import CidrMapping, CidrMappingDict
from .source_configuration import SourceConfiguration, SourceConfigurationDict
from .target_network import TargetNetwork, TargetNetworkDict
from .target_s3_configuration import TargetS3Configuration, TargetS3ConfigurationDict


class NetworkMigrationDefinition(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the network migration definition."""

    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    name: Optional[str] = UNSET
    """The name of the network migration definition."""

    description: Optional[str] = UNSET
    """A description of the network migration definition."""

    source_configurations: Optional[list[SourceConfiguration]] = Field(default=UNSET, alias="sourceConfigurations")
    """A list of source configurations for the network migration."""

    target_s3_configuration: Optional[TargetS3Configuration] = Field(default=UNSET, alias="targetS3Configuration")
    target_network: Optional[TargetNetwork] = Field(default=UNSET, alias="targetNetwork")
    target_deployment: Optional[str] = Field(default=UNSET, alias="targetDeployment")
    """The target deployment configuration for the migrated network."""

    vpc_provisioning_strategy: Optional[str] = Field(default=UNSET, alias="vpcProvisioningStrategy")
    """Indicates whether the migration creates new target VPCs or uses existing ones. CREATE_NEW provisions new target
    VPCs; USE_EXISTING migrates into existing VPCs in the target account."""

    cidr_mappings: Optional[list[CidrMapping]] = Field(default=UNSET, alias="cidrMappings")
    """A list of CIDR mappings that map original source CIDR ranges to updated target CIDR ranges. CIDR mappings apply
    only when vpcProvisioningStrategy is set to USE_EXISTING."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the network migration definition was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the network migration definition was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to the network migration definition."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """Scope tags for the network migration definition."""


class NetworkMigrationDefinitionDict(TypedDict):
    arn: NotRequired[str]
    network_migration_definition_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    source_configurations: NotRequired[list[SourceConfigurationDict]]
    target_s3_configuration: NotRequired[TargetS3ConfigurationDict]
    target_network: NotRequired[TargetNetworkDict]
    target_deployment: NotRequired[str]
    vpc_provisioning_strategy: NotRequired[str]
    cidr_mappings: NotRequired[list[CidrMappingDict]]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    scope_tags: NotRequired[dict[str, str]]
