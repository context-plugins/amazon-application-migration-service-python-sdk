from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApplicationsRequestFilters(SdkBaseModel):
    application_ids: Optional[list[str]] = Field(default=UNSET, alias="applicationIDs")
    """Filter applications list by application ID."""

    is_archived: Optional[bool] = Field(default=UNSET, alias="isArchived")
    """Filter applications list by archival status."""

    wave_ids: Optional[list[str]] = Field(default=UNSET, alias="waveIDs")
    """Filter applications list by wave ID."""


class ListApplicationsRequestFiltersDict(TypedDict):
    application_ids: NotRequired[list[str]]
    is_archived: NotRequired[bool]
    wave_ids: NotRequired[list[str]]
