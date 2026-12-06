from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateDiskConf(SdkBaseModel):
    volume_type: Optional[str] = Field(default=UNSET, alias="volumeType")
    """Launch template disk volume type configuration."""

    iops: Optional[int] = UNSET
    """Launch template disk iops configuration."""

    throughput: Optional[int] = UNSET
    """Launch template disk throughput configuration."""

    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="volumeInitializationRate")
    """Launch template disk volume initialization rate configuration."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="deleteOnTermination")
    """Launch template disk delete on termination configuration."""


class LaunchTemplateDiskConfDict(TypedDict):
    volume_type: NotRequired[str]
    iops: NotRequired[int]
    throughput: NotRequired[int]
    volume_initialization_rate: NotRequired[int]
    delete_on_termination: NotRequired[bool]
