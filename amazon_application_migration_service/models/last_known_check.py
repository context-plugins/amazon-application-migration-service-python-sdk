from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LastKnownCheck(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Last known check type."""

    name: Optional[str] = UNSET
    """Last known check name."""

    status: Optional[str] = UNSET
    """Last known check status."""

    error: Optional[str] = UNSET
    """Last known check error."""

    checked_at: Optional[str] = Field(default=UNSET, alias="checkedAt")
    """Last known check timestamp."""


class LastKnownCheckDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[str]
    error: NotRequired[str]
    checked_at: NotRequired[str]
