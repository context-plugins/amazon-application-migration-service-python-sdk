from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationAggregatedStatus(SdkBaseModel):
    last_update_date_time: Optional[str] = Field(default=UNSET, alias="lastUpdateDateTime")
    """Application aggregated status last update dateTime."""

    health_status: Optional[str] = Field(default=UNSET, alias="healthStatus")
    """Application aggregated status health status."""

    progress_status: Optional[str] = Field(default=UNSET, alias="progressStatus")
    """Application aggregated status progress status."""

    total_source_servers: Optional[int] = Field(default=UNSET, alias="totalSourceServers")
    """Application aggregated status total source servers amount."""


class ApplicationAggregatedStatusDict(TypedDict):
    last_update_date_time: NotRequired[str]
    health_status: NotRequired[str]
    progress_status: NotRequired[str]
    total_source_servers: NotRequired[int]
