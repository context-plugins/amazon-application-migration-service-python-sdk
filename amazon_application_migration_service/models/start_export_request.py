from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartExportRequest(SdkBaseModel):
    s3_bucket: str = Field(alias="s3Bucket")
    """Start export request s3 bucket."""

    s3_key: str = Field(alias="s3Key")
    """Start export request s3key."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """Start export request s3 bucket owner."""

    tags: Optional[dict[str, str]] = UNSET
    """Start export request tags."""


class StartExportRequestDict(TypedDict):
    s3_bucket: str
    s3_key: str
    s3_bucket_owner: NotRequired[str]
    tags: NotRequired[dict[str, str]]
