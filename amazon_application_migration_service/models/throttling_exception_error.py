from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """Reached throttling quota exception service code."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """Reached throttling quota exception."""

    retry_after_seconds: Optional[str] = Field(default=UNSET, alias="retryAfterSeconds")
    """Reached throttling quota exception will retry after x seconds."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    retry_after_seconds: NotRequired[str]
