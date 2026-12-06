from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateWaveRequest(SdkBaseModel):
    name: str
    """Wave name."""

    description: Optional[str] = UNSET
    """Wave description."""

    tags: Optional[dict[str, str]] = UNSET
    """Wave tags."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class CreateWaveRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
