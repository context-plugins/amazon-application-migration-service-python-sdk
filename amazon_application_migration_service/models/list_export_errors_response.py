from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task_error import ExportTaskError, ExportTaskErrorDict


class ListExportErrorsResponse(SdkBaseModel):
    items: Optional[list[ExportTaskError]] = UNSET
    """List export errors response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List export errors response next token."""


class ListExportErrorsResponseDict(TypedDict):
    items: NotRequired[list[ExportTaskErrorDict]]
    next_token: NotRequired[str]
