from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetReplicationConfigurationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Request to get Replication Configuration by Source Server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to get Replication Configuration by Account ID."""


class GetReplicationConfigurationRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
