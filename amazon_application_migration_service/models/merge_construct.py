from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MergeConstruct(SdkBaseModel):
    segment_id: Optional[str] = Field(default=UNSET, alias="segmentID")
    """The segment ID of the construct to merge."""

    construct_id: Optional[str] = Field(default=UNSET, alias="constructID")
    """The construct ID to merge."""


class MergeConstructDict(TypedDict):
    segment_id: NotRequired[str]
    construct_id: NotRequired[str]
