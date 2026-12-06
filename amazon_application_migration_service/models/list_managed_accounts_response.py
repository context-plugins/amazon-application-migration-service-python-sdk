from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_account import ManagedAccount, ManagedAccountDict


class ListManagedAccountsResponse(SdkBaseModel):
    items: list[ManagedAccount]
    """List managed accounts response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List managed accounts response next token."""


class ListManagedAccountsResponseDict(TypedDict):
    items: list[ManagedAccountDict]
    next_token: NotRequired[str]
