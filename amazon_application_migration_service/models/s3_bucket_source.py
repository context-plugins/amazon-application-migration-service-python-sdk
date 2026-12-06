from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3BucketSource(SdkBaseModel):
    s3_bucket: str = Field(alias="s3Bucket")
    """S3 bucket source s3 bucket."""

    s3_key: str = Field(alias="s3Key")
    """S3 bucket source s3 key."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """S3 bucket source s3 bucket owner."""


class S3BucketSourceDict(TypedDict):
    s3_bucket: str
    s3_key: str
    s3_bucket_owner: NotRequired[str]
