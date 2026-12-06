from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportTaskSummary(SdkBaseModel):
    servers_count: Optional[int] = Field(default=UNSET, alias="serversCount")
    """Export task summary servers count."""

    applications_count: Optional[int] = Field(default=UNSET, alias="applicationsCount")
    """Export task summary applications count."""

    waves_count: Optional[int] = Field(default=UNSET, alias="wavesCount")
    """Export task summary waves count."""


class ExportTaskSummaryDict(TypedDict):
    servers_count: NotRequired[int]
    applications_count: NotRequired[int]
    waves_count: NotRequired[int]
