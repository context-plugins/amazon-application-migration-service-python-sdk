from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_error_data import ExportErrorData, ExportErrorDataDict


class ExportTaskError(SdkBaseModel):
    error_date_time: Optional[str] = Field(default=UNSET, alias="errorDateTime")
    """Export task error datetime."""

    error_data: Optional[ExportErrorData] = Field(default=UNSET, alias="errorData")


class ExportTaskErrorDict(TypedDict):
    error_date_time: NotRequired[str]
    error_data: NotRequired[ExportErrorDataDict]
