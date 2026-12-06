from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Disk(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="deviceName")
    """The disk or device name."""

    bytes_: Optional[int] = Field(default=UNSET, alias="bytes")
    """The amount of storage on the disk in bytes."""


class DiskDict(TypedDict):
    device_name: NotRequired[str]
    bytes_: NotRequired[int]
