from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopReplicationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Stop Replication Request source server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Stop Replication Request account ID."""


class StopReplicationRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
