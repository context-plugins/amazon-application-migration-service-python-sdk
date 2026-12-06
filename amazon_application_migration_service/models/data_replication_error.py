from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataReplicationError(SdkBaseModel):
    error: Optional[str] = UNSET
    """Error in data replication."""

    raw_error: Optional[str] = Field(default=UNSET, alias="rawError")
    """Error in data replication."""


class DataReplicationErrorDict(TypedDict):
    error: NotRequired[str]
    raw_error: NotRequired[str]
