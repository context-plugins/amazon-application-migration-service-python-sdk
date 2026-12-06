from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationFailedResourceDetails(SdkBaseModel):
    logical_id: Optional[str] = Field(default=UNSET, alias="logicalID")
    """The logical ID of the failed resource."""

    status: Optional[str] = UNSET
    """The status of the failed resource."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason why the resource failed."""


class NetworkMigrationFailedResourceDetailsDict(TypedDict):
    logical_id: NotRequired[str]
    status: NotRequired[str]
    status_reason: NotRequired[str]
