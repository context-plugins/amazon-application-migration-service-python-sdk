from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_task import ImportTask, ImportTaskDict


class ListImportsResponse(SdkBaseModel):
    items: Optional[list[ImportTask]] = UNSET
    """List import response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List import response next token."""


class ListImportsResponseDict(TypedDict):
    items: NotRequired[list[ImportTaskDict]]
    next_token: NotRequired[str]
