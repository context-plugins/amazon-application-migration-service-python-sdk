from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceServerActionsRequestFilters(SdkBaseModel):
    action_ids: Optional[list[str]] = Field(default=UNSET, alias="actionIDs")
    """Action IDs to filter source server post migration custom actions by."""


class SourceServerActionsRequestFiltersDict(TypedDict):
    action_ids: NotRequired[list[str]]
