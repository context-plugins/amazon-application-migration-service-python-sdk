from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetNetworkUpdate(SdkBaseModel):
    topology: Optional[str] = UNSET
    """The updated network topology type."""

    inbound_cidr: Optional[str] = Field(default=UNSET, alias="inboundCidr")
    """The updated CIDR block for inbound traffic."""

    outbound_cidr: Optional[str] = Field(default=UNSET, alias="outboundCidr")
    """The updated CIDR block for outbound traffic."""

    inspection_cidr: Optional[str] = Field(default=UNSET, alias="inspectionCidr")
    """The updated CIDR block for inspection traffic."""


class TargetNetworkUpdateDict(TypedDict):
    topology: NotRequired[str]
    inbound_cidr: NotRequired[str]
    outbound_cidr: NotRequired[str]
    inspection_cidr: NotRequired[str]
