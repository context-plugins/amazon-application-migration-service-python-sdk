from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartCutoverRequest(SdkBaseModel):
    source_server_ids: list[str] = Field(alias="sourceServerIDs")
    """Start Cutover by Source Server IDs."""

    tags: Optional[dict[str, str]] = UNSET
    """Start Cutover by Tags."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Start Cutover by Account IDs"""


class StartCutoverRequestDict(TypedDict):
    source_server_ids: list[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
