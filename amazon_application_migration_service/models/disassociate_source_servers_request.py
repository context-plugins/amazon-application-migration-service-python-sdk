from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateSourceServersRequest(SdkBaseModel):
    application_id: str = Field(alias="applicationID")
    """Application ID."""

    source_server_ids: list[str] = Field(alias="sourceServerIDs")
    """Source server IDs list."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Account ID."""


class DisassociateSourceServersRequestDict(TypedDict):
    application_id: str
    source_server_ids: list[str]
    account_id: NotRequired[str]
