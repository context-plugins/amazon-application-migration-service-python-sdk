from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_mapper_segment_construct import (
    NetworkMigrationMapperSegmentConstruct,
    NetworkMigrationMapperSegmentConstructDict,
)


class ListNetworkMigrationMapperSegmentConstructsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationMapperSegmentConstruct]] = UNSET
    """A list of mapper segment constructs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationMapperSegmentConstructsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationMapperSegmentConstructDict]]
    next_token: NotRequired[str]
