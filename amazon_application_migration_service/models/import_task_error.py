from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_error_data import ImportErrorData, ImportErrorDataDict


class ImportTaskError(SdkBaseModel):
    error_date_time: Optional[str] = Field(default=UNSET, alias="errorDateTime")
    """Import task error datetime."""

    error_type: Optional[str] = Field(default=UNSET, alias="errorType")
    """Import task error type."""

    error_data: Optional[ImportErrorData] = Field(default=UNSET, alias="errorData")


class ImportTaskErrorDict(TypedDict):
    error_date_time: NotRequired[str]
    error_type: NotRequired[str]
    error_data: NotRequired[ImportErrorDataDict]
