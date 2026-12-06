from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Configuration(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="s3Bucket")
    """The name of the S3 bucket."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """The AWS account ID of the S3 bucket owner."""

    s3_key: Optional[str] = Field(default=UNSET, alias="s3Key")
    """The S3 key (path) for the object."""


class S3ConfigurationDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_bucket_owner: NotRequired[str]
    s3_key: NotRequired[str]
