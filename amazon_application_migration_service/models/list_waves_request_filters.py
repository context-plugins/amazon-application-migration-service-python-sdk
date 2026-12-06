from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListWavesRequestFilters(SdkBaseModel):
    wave_ids: Optional[list[str]] = Field(default=UNSET, alias="waveIDs")
    """Filter waves list by wave ID."""

    is_archived: Optional[bool] = Field(default=UNSET, alias="isArchived")
    """Filter waves list by archival status."""


class ListWavesRequestFiltersDict(TypedDict):
    wave_ids: NotRequired[list[str]]
    is_archived: NotRequired[bool]
