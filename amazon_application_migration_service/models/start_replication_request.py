from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartReplicationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """ID of source server on which to start replication."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID on which to start replication."""


class StartReplicationRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
