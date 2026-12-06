from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wave import Wave, WaveDict


class ListWavesResponse(SdkBaseModel):
    items: Optional[list[Wave]] = UNSET
    """Waves list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Response next token."""


class ListWavesResponseDict(TypedDict):
    items: NotRequired[list[WaveDict]]
    next_token: NotRequired[str]
