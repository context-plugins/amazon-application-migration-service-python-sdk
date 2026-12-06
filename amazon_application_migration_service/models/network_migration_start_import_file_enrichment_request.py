from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enrichment_source_s3_configuration import EnrichmentSourceS3Configuration, EnrichmentSourceS3ConfigurationDict
from .enrichment_target_s3_configuration import EnrichmentTargetS3Configuration, EnrichmentTargetS3ConfigurationDict


class NetworkMigrationStartImportFileEnrichmentRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    s3_bucket_source: EnrichmentSourceS3Configuration = Field(alias="s3BucketSource")
    s3_bucket_target: EnrichmentTargetS3Configuration = Field(alias="s3BucketTarget")
    ip_assignment_strategy: Optional[str] = Field(default=UNSET, alias="ipAssignmentStrategy")
    """The IP assignment strategy to use when enriching the import file. Can be STATIC or DYNAMIC."""


class NetworkMigrationStartImportFileEnrichmentRequestDict(TypedDict):
    client_token: NotRequired[str]
    s3_bucket_source: EnrichmentSourceS3ConfigurationDict
    s3_bucket_target: EnrichmentTargetS3ConfigurationDict
    ip_assignment_strategy: NotRequired[str]
