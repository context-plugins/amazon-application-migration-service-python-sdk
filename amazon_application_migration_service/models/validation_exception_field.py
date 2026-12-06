from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: Optional[str] = UNSET
    """Validate exception field name."""

    message: Optional[str] = UNSET
    """Validate exception field message."""


class ValidationExceptionFieldDict(TypedDict):
    name: NotRequired[str]
    message: NotRequired[str]
