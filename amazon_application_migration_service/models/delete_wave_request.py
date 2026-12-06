from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteWaveRequest(SdkBaseModel):
    wave_id: str = Field(alias="waveID")
    """Wave ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class DeleteWaveRequestDict(TypedDict):
    wave_id: str
    account_id: NotRequired[str]
