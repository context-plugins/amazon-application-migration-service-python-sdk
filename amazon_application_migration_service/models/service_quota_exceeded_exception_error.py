from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """Exceeded the service quota resource ID."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """Exceeded the service quota resource type."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """Exceeded the service quota service code."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """Exceeded the service quota code."""

    quota_value: Optional[int] = Field(default=UNSET, alias="quotaValue")
    """Exceeded the service quota value."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    quota_value: NotRequired[int]
