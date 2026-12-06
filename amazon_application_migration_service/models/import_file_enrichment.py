from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .checksum import Checksum, ChecksumDict
from .enrichment_target_s3_configuration import EnrichmentTargetS3Configuration, EnrichmentTargetS3ConfigurationDict


class ImportFileEnrichment(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the import file enrichment job."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the enrichment job was created."""

    ended_at: Optional[str] = Field(default=UNSET, alias="endedAt")
    """The timestamp when the enrichment job completed or failed."""

    status: Optional[str] = UNSET
    """The current status of the import file enrichment job."""

    status_details: Optional[str] = Field(default=UNSET, alias="statusDetails")
    """Detailed status information about the enrichment job."""

    checksum: Optional[Checksum] = UNSET
    s3_bucket_target: Optional[EnrichmentTargetS3Configuration] = Field(default=UNSET, alias="s3BucketTarget")


class ImportFileEnrichmentDict(TypedDict):
    job_id: NotRequired[str]
    created_at: NotRequired[str]
    ended_at: NotRequired[str]
    status: NotRequired[str]
    status_details: NotRequired[str]
    checksum: NotRequired[ChecksumDict]
    s3_bucket_target: NotRequired[EnrichmentTargetS3ConfigurationDict]
