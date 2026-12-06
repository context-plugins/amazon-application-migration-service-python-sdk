from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wave_aggregated_status import WaveAggregatedStatus, WaveAggregatedStatusDict


class Wave(SdkBaseModel):
    wave_id: Optional[str] = Field(default=UNSET, alias="waveID")
    """Wave ID."""

    arn: Optional[str] = UNSET
    """Wave ARN."""

    name: Optional[str] = UNSET
    """Wave name."""

    description: Optional[str] = UNSET
    """Wave description."""

    is_archived: Optional[bool] = Field(default=UNSET, alias="isArchived")
    """Wave archival status."""

    wave_aggregated_status: Optional[WaveAggregatedStatus] = Field(default=UNSET, alias="waveAggregatedStatus")
    creation_date_time: Optional[str] = Field(default=UNSET, alias="creationDateTime")
    """Wave creation dateTime."""

    last_modified_date_time: Optional[str] = Field(default=UNSET, alias="lastModifiedDateTime")
    """Wave last modified dateTime."""

    tags: Optional[dict[str, str]] = UNSET
    """Wave tags."""


class WaveDict(TypedDict):
    wave_id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    is_archived: NotRequired[bool]
    wave_aggregated_status: NotRequired[WaveAggregatedStatusDict]
    creation_date_time: NotRequired[str]
    last_modified_date_time: NotRequired[str]
    tags: NotRequired[dict[str, str]]
