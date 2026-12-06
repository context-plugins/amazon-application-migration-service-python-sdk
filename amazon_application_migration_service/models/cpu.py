from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cpu(SdkBaseModel):
    cores: Optional[int] = UNSET
    """The number of CPU cores on the source server."""

    model_name: Optional[str] = Field(default=UNSET, alias="modelName")
    """The source server's CPU model name."""


class CpuDict(TypedDict):
    cores: NotRequired[int]
    model_name: NotRequired[str]
