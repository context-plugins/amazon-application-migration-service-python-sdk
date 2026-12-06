from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_aggregated_status import ApplicationAggregatedStatus, ApplicationAggregatedStatusDict


class Application(SdkBaseModel):
    application_id: Optional[str] = Field(default=UNSET, alias="applicationID")
    """Application ID."""

    arn: Optional[str] = UNSET
    """Application ARN."""

    name: Optional[str] = UNSET
    """Application name."""

    description: Optional[str] = UNSET
    """Application description."""

    is_archived: Optional[bool] = Field(default=UNSET, alias="isArchived")
    """Application archival status."""

    application_aggregated_status: Optional[ApplicationAggregatedStatus] = Field(
        default=UNSET, alias="applicationAggregatedStatus"
    )
    creation_date_time: Optional[str] = Field(default=UNSET, alias="creationDateTime")
    """Application creation dateTime."""

    last_modified_date_time: Optional[str] = Field(default=UNSET, alias="lastModifiedDateTime")
    """Application last modified dateTime."""

    tags: Optional[dict[str, str]] = UNSET
    """Application tags."""

    wave_id: Optional[str] = Field(default=UNSET, alias="waveID")
    """Application wave ID."""


class ApplicationDict(TypedDict):
    application_id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    is_archived: NotRequired[bool]
    application_aggregated_status: NotRequired[ApplicationAggregatedStatusDict]
    creation_date_time: NotRequired[str]
    last_modified_date_time: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    wave_id: NotRequired[str]
