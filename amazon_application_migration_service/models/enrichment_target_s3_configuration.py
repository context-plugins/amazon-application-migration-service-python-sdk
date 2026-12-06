from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnrichmentTargetS3Configuration(SdkBaseModel):
    s3_bucket: str = Field(alias="s3Bucket")
    """The name of the S3 bucket where the enriched import file will be stored."""

    s3_bucket_owner: str = Field(alias="s3BucketOwner")
    """The AWS account ID of the target S3 bucket owner."""

    s3_key: str = Field(alias="s3Key")
    """The S3 key (path) where the enriched import file will be stored."""


class EnrichmentTargetS3ConfigurationDict(TypedDict):
    s3_bucket: str
    s3_bucket_owner: str
    s3_key: str
