from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetails(SdkBaseModel):
    message: Optional[str] = UNSET
    """Error details message."""

    code: Optional[str] = UNSET
    """Error details code."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """Error details resourceId."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """Error details resourceType."""


class ErrorDetailsDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
