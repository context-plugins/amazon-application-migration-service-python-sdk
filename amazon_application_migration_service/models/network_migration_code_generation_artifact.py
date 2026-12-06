from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .checksum import Checksum, ChecksumDict
from .s3_configuration import S3Configuration, S3ConfigurationDict


class NetworkMigrationCodeGenerationArtifact(SdkBaseModel):
    artifact_id: Optional[str] = Field(default=UNSET, alias="artifactID")
    """The unique identifier of the artifact."""

    artifact_type: Optional[str] = Field(default=UNSET, alias="artifactType")
    """The type of the generated artifact."""

    artifact_sub_type: Optional[str] = Field(default=UNSET, alias="artifactSubType")
    """The sub-type of the artifact for further classification."""

    logical_id: Optional[str] = Field(default=UNSET, alias="logicalID")
    """The logical identifier for the artifact."""

    output_s3_configuration: Optional[S3Configuration] = Field(default=UNSET, alias="outputS3Configuration")
    checksum: Optional[Checksum] = UNSET
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the artifact was created."""


class NetworkMigrationCodeGenerationArtifactDict(TypedDict):
    artifact_id: NotRequired[str]
    artifact_type: NotRequired[str]
    artifact_sub_type: NotRequired[str]
    logical_id: NotRequired[str]
    output_s3_configuration: NotRequired[S3ConfigurationDict]
    checksum: NotRequired[ChecksumDict]
    created_at: NotRequired[str]
