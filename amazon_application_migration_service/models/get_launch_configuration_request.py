from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLaunchConfigurationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Request to get Launch Configuration information by Source Server ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to get Launch Configuration information by Account ID."""


class GetLaunchConfigurationRequestDict(TypedDict):
    source_server_id: str
    account_id: NotRequired[str]
