from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_task_summary import ImportTaskSummary, ImportTaskSummaryDict
from .s3_bucket_source import S3BucketSource, S3BucketSourceDict


class ImportTask(SdkBaseModel):
    import_id: Optional[str] = Field(default=UNSET, alias="importID")
    """Import task id."""

    arn: Optional[str] = UNSET
    """ImportTask arn."""

    s3_bucket_source: Optional[S3BucketSource] = Field(default=UNSET, alias="s3BucketSource")
    creation_date_time: Optional[str] = Field(default=UNSET, alias="creationDateTime")
    """Import task creation datetime."""

    end_date_time: Optional[str] = Field(default=UNSET, alias="endDateTime")
    """Import task end datetime."""

    status: Optional[str] = UNSET
    """Import task status."""

    progress_percentage: Optional[float] = Field(default=UNSET, alias="progressPercentage")
    """Import task progress percentage."""

    summary: Optional[ImportTaskSummary] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """Import task tags."""


class ImportTaskDict(TypedDict):
    import_id: NotRequired[str]
    arn: NotRequired[str]
    s3_bucket_source: NotRequired[S3BucketSourceDict]
    creation_date_time: NotRequired[str]
    end_date_time: NotRequired[str]
    status: NotRequired[str]
    progress_percentage: NotRequired[float]
    summary: NotRequired[ImportTaskSummaryDict]
    tags: NotRequired[dict[str, str]]
