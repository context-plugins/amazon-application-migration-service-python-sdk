from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnarchiveApplicationRequest(SdkBaseModel):
    application_id: str = Field(alias="applicationID")
    """Application ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class UnarchiveApplicationRequestDict(TypedDict):
    application_id: str
    account_id: NotRequired[str]
