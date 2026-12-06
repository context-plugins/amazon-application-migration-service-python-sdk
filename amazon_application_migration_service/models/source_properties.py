from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cpu import Cpu, CpuDict
from .disk import Disk, DiskDict
from .identification_hints import IdentificationHints, IdentificationHintsDict
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .os import Os, OsDict


class SourceProperties(SdkBaseModel):
    last_updated_date_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedDateTime")
    """Source server last update date and time."""

    recommended_instance_type: Optional[str] = Field(default=UNSET, alias="recommendedInstanceType")
    """Source server recommended instance type."""

    identification_hints: Optional[IdentificationHints] = Field(default=UNSET, alias="identificationHints")
    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="networkInterfaces")
    """Source server network interfaces."""

    disks: Optional[list[Disk]] = UNSET
    """Source Server disks."""

    cpus: Optional[list[Cpu]] = UNSET
    """Source Server CPUs."""

    ram_bytes: Optional[int] = Field(default=UNSET, alias="ramBytes")
    """Source server RAM in bytes."""

    os: Optional[Os] = UNSET


class SourcePropertiesDict(TypedDict):
    last_updated_date_time: NotRequired[str]
    recommended_instance_type: NotRequired[str]
    identification_hints: NotRequired[IdentificationHintsDict]
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
    disks: NotRequired[list[DiskDict]]
    cpus: NotRequired[list[CpuDict]]
    ram_bytes: NotRequired[int]
    os: NotRequired[OsDict]
