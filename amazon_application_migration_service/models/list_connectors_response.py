from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector import Connector, ConnectorDict


class ListConnectorsResponse(SdkBaseModel):
    items: Optional[list[Connector]] = UNSET
    """List connectors response items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """List connectors response next token."""


class ListConnectorsResponseDict(TypedDict):
    items: NotRequired[list[ConnectorDict]]
    next_token: NotRequired[str]
