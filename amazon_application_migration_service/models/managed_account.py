from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Managed account, account ID."""


class ManagedAccountDict(TypedDict):
    account_id: NotRequired[str]
