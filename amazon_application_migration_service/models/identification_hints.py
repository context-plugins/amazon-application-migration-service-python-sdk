from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentificationHints(SdkBaseModel):
    fqdn: Optional[str] = UNSET
    """FQDN address identification hint."""

    hostname: Optional[str] = UNSET
    """Hostname identification hint."""

    vm_ware_uuid: Optional[str] = Field(default=UNSET, alias="vmWareUuid")
    """vmWare UUID identification hint."""

    aws_instance_id: Optional[str] = Field(default=UNSET, alias="awsInstanceID")
    """AWS Instance ID identification hint."""

    vm_path: Optional[str] = Field(default=UNSET, alias="vmPath")
    """vCenter VM path identification hint."""


class IdentificationHintsDict(TypedDict):
    fqdn: NotRequired[str]
    hostname: NotRequired[str]
    vm_ware_uuid: NotRequired[str]
    aws_instance_id: NotRequired[str]
    vm_path: NotRequired[str]
