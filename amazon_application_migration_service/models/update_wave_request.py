from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateWaveRequest(SdkBaseModel):
    wave_id: str = Field(alias="waveID")
    """Wave ID."""

    name: Optional[str] = UNSET
    """Wave name."""

    description: Optional[str] = UNSET
    """Wave description."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class UpdateWaveRequestDict(TypedDict):
    wave_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    account_id: NotRequired[str]
