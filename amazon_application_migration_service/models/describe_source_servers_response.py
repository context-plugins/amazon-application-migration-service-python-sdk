from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_server import SourceServer, SourceServerDict


class DescribeSourceServersResponse(SdkBaseModel):
    items: Optional[list[SourceServer]] = UNSET
    """The list of returned Source Servers."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token of the next Source Server to retrieve."""


class DescribeSourceServersResponseDict(TypedDict):
    items: NotRequired[list[SourceServerDict]]
    next_token: NotRequired[str]
