from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_code_generation_artifact import (
    NetworkMigrationCodeGenerationArtifact,
    NetworkMigrationCodeGenerationArtifactDict,
)


class NetworkMigrationCodeGenerationSegment(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the code generation job."""

    network_migration_execution_id: Optional[str] = Field(default=UNSET, alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    segment_id: Optional[str] = Field(default=UNSET, alias="segmentID")
    """The unique identifier of the segment."""

    segment_type: Optional[str] = Field(default=UNSET, alias="segmentType")
    """The type of the segment."""

    logical_id: Optional[str] = Field(default=UNSET, alias="logicalID")
    """The logical identifier for the segment."""

    mapper_segment_id: Optional[str] = Field(default=UNSET, alias="mapperSegmentID")
    """The ID of the mapper segment that this code generation segment was created from."""

    artifacts: Optional[list[NetworkMigrationCodeGenerationArtifact]] = UNSET
    """A list of artifacts generated for this segment."""

    referenced_segments: Optional[list[str]] = Field(default=UNSET, alias="referencedSegments")
    """A list of other segments that this segment depends on or references."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the segment was created."""


class NetworkMigrationCodeGenerationSegmentDict(TypedDict):
    job_id: NotRequired[str]
    network_migration_execution_id: NotRequired[str]
    network_migration_definition_id: NotRequired[str]
    segment_id: NotRequired[str]
    segment_type: NotRequired[str]
    logical_id: NotRequired[str]
    mapper_segment_id: NotRequired[str]
    artifacts: NotRequired[list[NetworkMigrationCodeGenerationArtifactDict]]
    referenced_segments: NotRequired[list[str]]
    created_at: NotRequired[str]
