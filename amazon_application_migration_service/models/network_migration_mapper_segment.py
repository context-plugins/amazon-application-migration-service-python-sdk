from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .checksum import Checksum, ChecksumDict
from .s3_configuration import S3Configuration, S3ConfigurationDict


class NetworkMigrationMapperSegment(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the job that created this segment."""

    network_migration_execution_id: Optional[str] = Field(default=UNSET, alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    segment_id: Optional[str] = Field(default=UNSET, alias="segmentID")
    """The unique identifier of the segment."""

    segment_type: Optional[str] = Field(default=UNSET, alias="segmentType")
    """The category of the network migration segment. A segment groups the network constructs (such as VPCs, subnets,
    and security groups) that are migrated together. Valid values: WORKLOAD, APPLIANCE."""

    name: Optional[str] = UNSET
    """The name of the segment."""

    description: Optional[str] = UNSET
    """A description of the segment."""

    logical_id: Optional[str] = Field(default=UNSET, alias="logicalID")
    """The logical identifier for the segment in the infrastructure code."""

    checksum: Optional[Checksum] = UNSET
    output_s3_configuration: Optional[S3Configuration] = Field(default=UNSET, alias="outputS3Configuration")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the segment was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the segment was last updated."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """Scope tags for the segment."""

    target_account: Optional[str] = Field(default=UNSET, alias="targetAccount")
    """The target AWS account where this segment will be deployed."""

    referenced_segments: Optional[list[str]] = Field(default=UNSET, alias="referencedSegments")
    """A list of other segments that this segment depends on or references."""


class NetworkMigrationMapperSegmentDict(TypedDict):
    job_id: NotRequired[str]
    network_migration_execution_id: NotRequired[str]
    network_migration_definition_id: NotRequired[str]
    segment_id: NotRequired[str]
    segment_type: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    logical_id: NotRequired[str]
    checksum: NotRequired[ChecksumDict]
    output_s3_configuration: NotRequired[S3ConfigurationDict]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    scope_tags: NotRequired[dict[str, str]]
    target_account: NotRequired[str]
    referenced_segments: NotRequired[list[str]]
