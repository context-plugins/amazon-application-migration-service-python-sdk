from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application import Application, ApplicationDict


class ListApplicationsResponse(SdkBaseModel):
    items: Optional[list[Application]] = UNSET
    """Applications list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Response next token."""


class ListApplicationsResponseDict(TypedDict):
    items: NotRequired[list[ApplicationDict]]
    next_token: NotRequired[str]
