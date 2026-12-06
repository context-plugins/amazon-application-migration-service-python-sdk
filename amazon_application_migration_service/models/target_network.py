from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetNetwork(SdkBaseModel):
    topology: str
    """The network topology type for the target environment."""

    inbound_cidr: Optional[str] = Field(default=UNSET, alias="inboundCidr")
    """The CIDR block for inbound traffic in the target network."""

    outbound_cidr: Optional[str] = Field(default=UNSET, alias="outboundCidr")
    """The CIDR block for outbound traffic in the target network."""

    inspection_cidr: Optional[str] = Field(default=UNSET, alias="inspectionCidr")
    """The CIDR block for inspection traffic in the target network."""


class TargetNetworkDict(TypedDict):
    topology: str
    inbound_cidr: NotRequired[str]
    outbound_cidr: NotRequired[str]
    inspection_cidr: NotRequired[str]
