from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MarkAsArchivedRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Mark as archived by Source Server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Mark as archived by Account ID."""


class MarkAsArchivedRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
