from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WaveAggregatedStatus(SdkBaseModel):
    last_update_date_time: Optional[str] = Field(default=UNSET, alias="lastUpdateDateTime")
    """Wave aggregated status last update dateTime."""

    replication_started_date_time: Optional[str] = Field(default=UNSET, alias="replicationStartedDateTime")
    """DateTime marking when the first source server in the wave started replication."""

    health_status: Optional[str] = Field(default=UNSET, alias="healthStatus")
    """Wave aggregated status health status."""

    progress_status: Optional[str] = Field(default=UNSET, alias="progressStatus")
    """Wave aggregated status progress status."""

    total_applications: Optional[int] = Field(default=UNSET, alias="totalApplications")
    """Wave aggregated status total applications amount."""


class WaveAggregatedStatusDict(TypedDict):
    last_update_date_time: NotRequired[str]
    replication_started_date_time: NotRequired[str]
    health_status: NotRequired[str]
    progress_status: NotRequired[str]
    total_applications: NotRequired[int]
