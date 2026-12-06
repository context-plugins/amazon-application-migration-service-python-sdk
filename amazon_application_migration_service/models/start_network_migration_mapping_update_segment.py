from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartNetworkMigrationMappingUpdateSegment(SdkBaseModel):
    segment_id: str = Field(alias="segmentID")
    """The ID of the segment to update."""

    target_account: Optional[str] = Field(default=UNSET, alias="targetAccount")
    """The updated target AWS account for the segment."""

    scope_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="scopeTags")
    """The updated scope tags for the segment."""


class StartNetworkMigrationMappingUpdateSegmentDict(TypedDict):
    segment_id: str
    target_account: NotRequired[str]
    scope_tags: NotRequired[dict[str, str]]
