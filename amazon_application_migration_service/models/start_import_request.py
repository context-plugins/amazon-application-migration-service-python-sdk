from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_bucket_source import S3BucketSource, S3BucketSourceDict


class StartImportRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Start import request client token."""

    s3_bucket_source: S3BucketSource = Field(alias="s3BucketSource")
    tags: Optional[dict[str, str]] = UNSET
    """Start import request tags."""


class StartImportRequestDict(TypedDict):
    client_token: NotRequired[str]
    s3_bucket_source: S3BucketSourceDict
    tags: NotRequired[dict[str, str]]
