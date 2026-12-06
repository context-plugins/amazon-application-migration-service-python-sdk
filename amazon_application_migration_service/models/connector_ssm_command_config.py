from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorSsmCommandConfig(SdkBaseModel):
    s3_output_enabled: bool = Field(alias="s3OutputEnabled")
    """Connector SSM command config S3 output enabled."""

    output_s3_bucket_name: Optional[str] = Field(default=UNSET, alias="outputS3BucketName")
    """Connector SSM command config output S3 bucket name."""

    cloud_watch_output_enabled: bool = Field(alias="cloudWatchOutputEnabled")
    """Connector SSM command config CloudWatch output enabled."""

    cloud_watch_log_group_name: Optional[str] = Field(default=UNSET, alias="cloudWatchLogGroupName")
    """Connector SSM command config CloudWatch log group name."""


class ConnectorSsmCommandConfigDict(TypedDict):
    s3_output_enabled: bool
    output_s3_bucket_name: NotRequired[str]
    cloud_watch_output_enabled: bool
    cloud_watch_log_group_name: NotRequired[str]
