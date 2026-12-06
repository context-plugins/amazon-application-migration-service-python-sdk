from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_document import SsmDocument, SsmDocumentDict


class PostLaunchActions(SdkBaseModel):
    deployment: Optional[str] = UNSET
    """Deployment type in which AWS Systems Manager Documents will be executed."""

    s3_log_bucket: Optional[str] = Field(default=UNSET, alias="s3LogBucket")
    """AWS Systems Manager Command's logs S3 log bucket."""

    s3_output_key_prefix: Optional[str] = Field(default=UNSET, alias="s3OutputKeyPrefix")
    """AWS Systems Manager Command's logs S3 output key prefix."""

    cloud_watch_log_group_name: Optional[str] = Field(default=UNSET, alias="cloudWatchLogGroupName")
    """AWS Systems Manager Command's CloudWatch log group name."""

    ssm_documents: Optional[list[SsmDocument]] = Field(default=UNSET, alias="ssmDocuments")
    """AWS Systems Manager Documents."""


class PostLaunchActionsDict(TypedDict):
    deployment: NotRequired[str]
    s3_log_bucket: NotRequired[str]
    s3_output_key_prefix: NotRequired[str]
    cloud_watch_log_group_name: NotRequired[str]
    ssm_documents: NotRequired[list[SsmDocumentDict]]
