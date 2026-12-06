from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """Resource ID not found error."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """Resource type not found error."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
