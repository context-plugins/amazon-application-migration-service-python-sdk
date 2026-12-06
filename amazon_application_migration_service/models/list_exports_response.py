from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task import ExportTask, ExportTaskDict


class ListExportsResponse(SdkBaseModel):
    items: Optional[list[ExportTask]] = UNSET
    """List export response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List export response next token."""


class ListExportsResponseDict(TypedDict):
    items: NotRequired[list[ExportTaskDict]]
    next_token: NotRequired[str]
