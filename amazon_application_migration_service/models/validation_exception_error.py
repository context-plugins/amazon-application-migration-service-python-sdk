from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET
    reason: Optional[str] = UNSET
    """Validate exception reason."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """Validate exception field list."""


class ValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
    reason: NotRequired[str]
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
