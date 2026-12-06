from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_server_action_document import SourceServerActionDocument, SourceServerActionDocumentDict


class ListSourceServerActionsResponse(SdkBaseModel):
    items: Optional[list[SourceServerActionDocument]] = UNSET
    """List of source server post migration custom actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned when listing source server post migration custom actions."""


class ListSourceServerActionsResponseDict(TypedDict):
    items: NotRequired[list[SourceServerActionDocumentDict]]
    next_token: NotRequired[str]
