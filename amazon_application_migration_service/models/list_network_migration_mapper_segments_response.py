from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_mapper_segment import NetworkMigrationMapperSegment, NetworkMigrationMapperSegmentDict


class ListNetworkMigrationMapperSegmentsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationMapperSegment]] = UNSET
    """A list of mapper segments."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationMapperSegmentsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationMapperSegmentDict]]
    next_token: NotRequired[str]
