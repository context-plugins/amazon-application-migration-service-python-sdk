from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSourceServerReplicationTypeRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """ID of source server on which to update replication type."""

    replication_type: str = Field(alias="replicationType")
    """Replication type to which to update source server."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID on which to update replication type."""


class UpdateSourceServerReplicationTypeRequestDict(TypedDict):
    source_server_id: str
    replication_type: str
    account_id: NotRequired[str]
