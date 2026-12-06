from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TerminateTargetInstancesRequest(SdkBaseModel):
    source_server_ids: list[str] = Field(alias="sourceServerIDs")
    """Terminate Target instance by Source Server IDs."""

    tags: Optional[dict[str, str]] = UNSET
    """Terminate Target instance by Tags."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Terminate Target instance by Account ID"""


class TerminateTargetInstancesRequestDict(TypedDict):
    source_server_ids: list[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
