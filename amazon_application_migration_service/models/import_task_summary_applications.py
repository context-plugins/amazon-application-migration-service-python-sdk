from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportTaskSummaryApplications(SdkBaseModel):
    created_count: Optional[int] = Field(default=UNSET, alias="createdCount")
    """Import task summary applications created count."""

    modified_count: Optional[int] = Field(default=UNSET, alias="modifiedCount")
    """Import task summary applications modified count."""


class ImportTaskSummaryApplicationsDict(TypedDict):
    created_count: NotRequired[int]
    modified_count: NotRequired[int]
