from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportTaskSummaryWaves(SdkBaseModel):
    created_count: Optional[int] = Field(default=UNSET, alias="createdCount")
    """Import task summary waves created count."""

    modified_count: Optional[int] = Field(default=UNSET, alias="modifiedCount")
    """Import task summary waves modified count."""


class ImportTaskSummaryWavesDict(TypedDict):
    created_count: NotRequired[int]
    modified_count: NotRequired[int]
