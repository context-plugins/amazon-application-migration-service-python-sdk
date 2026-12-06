from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterface(SdkBaseModel):
    mac_address: Optional[str] = Field(default=UNSET, alias="macAddress")
    """Network interface Mac address."""

    ips: Optional[list[str]] = UNSET
    """Network interface IPs."""

    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    """Network interface primary IP."""


class NetworkInterfaceDict(TypedDict):
    mac_address: NotRequired[str]
    ips: NotRequired[list[str]]
    is_primary: NotRequired[bool]
