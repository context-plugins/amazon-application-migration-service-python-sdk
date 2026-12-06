from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListExportErrorsRequest(SdkBaseModel):
    export_id: str = Field(alias="exportID")
    """List export errors request export id."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """List export errors request max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List export errors request next token."""


class ListExportErrorsRequestDict(TypedDict):
    export_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
