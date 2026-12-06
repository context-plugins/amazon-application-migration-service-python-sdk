from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisconnectFromServiceRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Request to disconnect Source Server from service by Server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to disconnect Source Server from service by Account ID."""


class DisconnectFromServiceRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
