from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportTaskSummaryServers(SdkBaseModel):
    created_count: Optional[int] = Field(default=UNSET, alias="createdCount")
    """Import task summary servers created count."""

    modified_count: Optional[int] = Field(default=UNSET, alias="modifiedCount")
    """Import task summary servers modified count."""


class ImportTaskSummaryServersDict(TypedDict):
    created_count: NotRequired[int]
    modified_count: NotRequired[int]
