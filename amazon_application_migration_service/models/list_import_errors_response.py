from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_task_error import ImportTaskError, ImportTaskErrorDict


class ListImportErrorsResponse(SdkBaseModel):
    items: Optional[list[ImportTaskError]] = UNSET
    """List imports errors response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List imports errors response next token."""


class ListImportErrorsResponseDict(TypedDict):
    items: NotRequired[list[ImportTaskErrorDict]]
    next_token: NotRequired[str]
