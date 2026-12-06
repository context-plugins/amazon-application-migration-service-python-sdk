from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListNetworkMigrationCodeGenerationSegmentsFilters(SdkBaseModel):
    segment_ids: Optional[list[str]] = Field(default=UNSET, alias="segmentIDs")
    """A list of segment IDs to filter by."""


class ListNetworkMigrationCodeGenerationSegmentsFiltersDict(TypedDict):
    segment_ids: NotRequired[list[str]]
