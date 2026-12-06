from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cidr_mapping import CidrMapping, CidrMappingDict
from .source_configuration import SourceConfiguration, SourceConfigurationDict
from .target_network_update import TargetNetworkUpdate, TargetNetworkUpdateDict
from .target_s3_configuration_update import TargetS3ConfigurationUpdate, TargetS3ConfigurationUpdateDict


class NetworkMigrationUpdateNetworkMigrationDefinitionRequest(SdkBaseModel):
    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition to update."""

    name: Optional[str] = UNSET
    """The updated name of the network migration definition."""

    description: Optional[str] = UNSET
    """The updated description of the network migration definition."""

    source_configurations: Optional[list[SourceConfiguration]] = Field(default=UNSET, alias="sourceConfigurations")
    """The updated list of source configurations."""

    target_s3_configuration: Optional[TargetS3ConfigurationUpdate] = Field(default=UNSET, alias="targetS3Configuration")
    target_network: Optional[TargetNetworkUpdate] = Field(default=UNSET, alias="targetNetwork")
    target_deployment: Optional[str] = Field(default=UNSET, alias="targetDeployment")
    """The updated target deployment configuration."""

    vpc_provisioning_strategy: Optional[str] = Field(default=UNSET, alias="vpcProvisioningStrategy")
    """Updates whether the migration creates new target VPCs or uses existing ones. Set to USE_EXISTING to migrate into
    existing VPCs in the target account, or to CREATE_NEW to provision new target VPCs."""

    cidr_mappings: Optional[list[CidrMapping]] = Field(default=UNSET, alias="cidrMappings")
    """The updated list of CIDR mappings that map original source CIDR ranges to updated target CIDR ranges. CIDR
    mappings can be provided only when vpcProvisioningStrategy is set to USE_EXISTING."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """The updated scope tags for the network migration definition."""


class NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict(TypedDict):
    network_migration_definition_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    source_configurations: NotRequired[list[SourceConfigurationDict]]
    target_s3_configuration: NotRequired[TargetS3ConfigurationUpdateDict]
    target_network: NotRequired[TargetNetworkUpdateDict]
    target_deployment: NotRequired[str]
    vpc_provisioning_strategy: NotRequired[str]
    cidr_mappings: NotRequired[list[CidrMappingDict]]
    scope_tags: NotRequired[dict[str, str]]
