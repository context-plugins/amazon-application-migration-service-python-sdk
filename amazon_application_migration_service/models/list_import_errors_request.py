from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImportErrorsRequest(SdkBaseModel):
    import_id: str = Field(alias="importID")
    """List import errors request import id."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """List import errors request max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List import errors request next token."""


class ListImportErrorsRequestDict(TypedDict):
    import_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
