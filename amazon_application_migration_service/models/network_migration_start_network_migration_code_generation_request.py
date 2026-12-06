from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationStartNetworkMigrationCodeGenerationRequest(SdkBaseModel):
    network_migration_execution_id: str = Field(alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: str = Field(alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    code_generation_output_format_types: Optional[list[str]] = Field(
        default=UNSET, alias="codeGenerationOutputFormatTypes"
    )
    """The output format types for code generation, such as CloudFormation or Terraform."""


class NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict(TypedDict):
    network_migration_execution_id: str
    network_migration_definition_id: str
    code_generation_output_format_types: NotRequired[list[str]]
