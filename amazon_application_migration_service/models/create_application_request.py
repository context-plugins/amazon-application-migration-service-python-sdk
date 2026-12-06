from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApplicationRequest(SdkBaseModel):
    name: str
    """Application name."""

    description: Optional[str] = UNSET
    """Application description."""

    tags: Optional[dict[str, str]] = UNSET
    """Application tags."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class CreateApplicationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
