from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListNetworkMigrationMapperSegmentConstructsFilters(SdkBaseModel):
    construct_ids: Optional[list[str]] = Field(default=UNSET, alias="constructIDs")
    """A list of construct IDs to filter by."""

    construct_types: Optional[list[str]] = Field(default=UNSET, alias="constructTypes")
    """A list of construct types to filter by."""


class ListNetworkMigrationMapperSegmentConstructsFiltersDict(TypedDict):
    construct_ids: NotRequired[list[str]]
    construct_types: NotRequired[list[str]]
