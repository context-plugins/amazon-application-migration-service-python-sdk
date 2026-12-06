from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryDataReplicationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Retry data replication for Source Server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Retry data replication for Account ID."""


class RetryDataReplicationRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
