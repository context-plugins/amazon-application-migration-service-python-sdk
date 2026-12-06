from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinalizeCutoverRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Request to finalize Cutover by Source Server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to finalize Cutover by Source Account ID."""


class FinalizeCutoverRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
