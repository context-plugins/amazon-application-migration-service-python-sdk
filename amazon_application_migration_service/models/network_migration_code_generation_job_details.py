from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_generation_output_format_status_details import (
    CodeGenerationOutputFormatStatusDetails,
    CodeGenerationOutputFormatStatusDetailsDict,
)


class NetworkMigrationCodeGenerationJobDetails(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the code generation job."""

    network_migration_execution_id: Optional[str] = Field(default=UNSET, alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the job was created."""

    ended_at: Optional[str] = Field(default=UNSET, alias="endedAt")
    """The timestamp when the job completed or failed."""

    status: Optional[str] = UNSET
    """The current status of the code generation job."""

    status_details: Optional[str] = Field(default=UNSET, alias="statusDetails")
    """Detailed status information about the job."""

    code_generation_output_format_status_details_map: Optional[
        dict[str, CodeGenerationOutputFormatStatusDetails]
    ] = Field(default=UNSET, alias="codeGenerationOutputFormatStatusDetailsMap")
    """A map of output format types to their status details."""


class NetworkMigrationCodeGenerationJobDetailsDict(TypedDict):
    job_id: NotRequired[str]
    network_migration_execution_id: NotRequired[str]
    network_migration_definition_id: NotRequired[str]
    created_at: NotRequired[str]
    ended_at: NotRequired[str]
    status: NotRequired[str]
    status_details: NotRequired[str]
    code_generation_output_format_status_details_map: NotRequired[
        dict[str, CodeGenerationOutputFormatStatusDetailsDict]
    ]
