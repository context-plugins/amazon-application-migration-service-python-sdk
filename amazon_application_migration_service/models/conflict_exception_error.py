from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_details import ErrorDetails, ErrorDetailsDict


class ConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """A conflict occurred when prompting for the Resource ID."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """A conflict occurred when prompting for resource type."""

    errors: Optional[list[ErrorDetails]] = UNSET
    """Conflict Exception specific errors."""


class ConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    errors: NotRequired[list[ErrorDetailsDict]]
