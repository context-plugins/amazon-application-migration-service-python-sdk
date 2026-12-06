from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task_summary import ExportTaskSummary, ExportTaskSummaryDict


class ExportTask(SdkBaseModel):
    export_id: Optional[str] = Field(default=UNSET, alias="exportID")
    """Export task id."""

    arn: Optional[str] = UNSET
    """ExportTask arn."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="s3Bucket")
    """Export task s3 bucket."""

    s3_key: Optional[str] = Field(default=UNSET, alias="s3Key")
    """Export task s3 key."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """Export task s3 bucket owner."""

    creation_date_time: Optional[str] = Field(default=UNSET, alias="creationDateTime")
    """Export task creation datetime."""

    end_date_time: Optional[str] = Field(default=UNSET, alias="endDateTime")
    """Export task end datetime."""

    status: Optional[str] = UNSET
    """Export task status."""

    progress_percentage: Optional[float] = Field(default=UNSET, alias="progressPercentage")
    """Export task progress percentage."""

    summary: Optional[ExportTaskSummary] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """Export task tags."""


class ExportTaskDict(TypedDict):
    export_id: NotRequired[str]
    arn: NotRequired[str]
    s3_bucket: NotRequired[str]
    s3_key: NotRequired[str]
    s3_bucket_owner: NotRequired[str]
    creation_date_time: NotRequired[str]
    end_date_time: NotRequired[str]
    status: NotRequired[str]
    progress_percentage: NotRequired[float]
    summary: NotRequired[ExportTaskSummaryDict]
    tags: NotRequired[dict[str, str]]
