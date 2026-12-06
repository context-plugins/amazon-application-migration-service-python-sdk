from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListManagedAccountsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """List managed accounts request max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List managed accounts request next token."""


class ListManagedAccountsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
