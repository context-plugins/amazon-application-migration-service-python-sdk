from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartTestRequest(SdkBaseModel):
    source_server_ids: list[str] = Field(alias="sourceServerIDs")
    """Start Test for Source Server IDs."""

    tags: Optional[dict[str, str]] = UNSET
    """Start Test by Tags."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Start Test for Account ID."""


class StartTestRequestDict(TypedDict):
    source_server_ids: list[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
