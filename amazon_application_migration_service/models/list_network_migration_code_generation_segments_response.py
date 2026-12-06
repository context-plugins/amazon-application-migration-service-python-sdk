from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_code_generation_segment import (
    NetworkMigrationCodeGenerationSegment,
    NetworkMigrationCodeGenerationSegmentDict,
)


class ListNetworkMigrationCodeGenerationSegmentsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationCodeGenerationSegment]] = UNSET
    """A list of network migration code generation segments."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationCodeGenerationSegmentsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationCodeGenerationSegmentDict]]
    next_token: NotRequired[str]
