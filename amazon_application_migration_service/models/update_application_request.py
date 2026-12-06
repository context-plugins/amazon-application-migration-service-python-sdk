from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateApplicationRequest(SdkBaseModel):
    application_id: str = Field(alias="applicationID")
    """Application ID."""

    name: Optional[str] = UNSET
    """Application name."""

    description: Optional[str] = UNSET
    """Application description."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class UpdateApplicationRequestDict(TypedDict):
    application_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    account_id: NotRequired[str]
