from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateApplicationsRequest(SdkBaseModel):
    wave_id: str = Field(alias="waveID")
    """Wave ID."""

    application_ids: list[str] = Field(alias="applicationIDs")
    """Application IDs list."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class DisassociateApplicationsRequestDict(TypedDict):
    wave_id: str
    application_ids: list[str]
    account_id: NotRequired[str]
