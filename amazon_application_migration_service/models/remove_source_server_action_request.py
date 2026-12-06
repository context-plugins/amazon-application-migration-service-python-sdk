from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveSourceServerActionRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Source server ID of the post migration custom action to remove."""

    action_id: str = Field(alias="actionID")
    """Source server post migration custom action ID to remove."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Source server post migration account ID."""


class RemoveSourceServerActionRequestDict(TypedDict):
    source_server_id: str
    action_id: str
    account_id: NotRequired[str]
