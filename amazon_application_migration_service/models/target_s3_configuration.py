from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetS3Configuration(SdkBaseModel):
    s3_bucket: str = Field(alias="s3Bucket")
    """The name of the S3 bucket for target artifacts."""

    s3_bucket_owner: str = Field(alias="s3BucketOwner")
    """The AWS account ID of the S3 bucket owner."""


class TargetS3ConfigurationDict(TypedDict):
    s3_bucket: str
    s3_bucket_owner: str
