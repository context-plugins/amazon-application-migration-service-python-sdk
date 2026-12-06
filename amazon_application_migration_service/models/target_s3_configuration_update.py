from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetS3ConfigurationUpdate(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="s3Bucket")
    """The updated name of the S3 bucket."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """The updated AWS account ID of the S3 bucket owner."""


class TargetS3ConfigurationUpdateDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_bucket_owner: NotRequired[str]
