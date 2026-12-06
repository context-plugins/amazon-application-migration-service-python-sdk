from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VcenterClient(SdkBaseModel):
    vcenter_client_id: Optional[str] = Field(default=UNSET, alias="vcenterClientID")
    """ID of vCenter client."""

    arn: Optional[str] = UNSET
    """Arn of vCenter client."""

    hostname: Optional[str] = UNSET
    """Hostname of vCenter client ."""

    vcenter_uuid: Optional[str] = Field(default=UNSET, alias="vcenterUUID")
    """Vcenter UUID of vCenter client."""

    datacenter_name: Optional[str] = Field(default=UNSET, alias="datacenterName")
    """Datacenter name of vCenter client."""

    last_seen_datetime: Optional[str] = Field(default=UNSET, alias="lastSeenDatetime")
    """Last seen time of vCenter client."""

    source_server_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="sourceServerTags")
    """Tags for Source Server of vCenter client."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for vCenter client."""


class VcenterClientDict(TypedDict):
    vcenter_client_id: NotRequired[str]
    arn: NotRequired[str]
    hostname: NotRequired[str]
    vcenter_uuid: NotRequired[str]
    datacenter_name: NotRequired[str]
    last_seen_datetime: NotRequired[str]
    source_server_tags: NotRequired[dict[str, str]]
    tags: NotRequired[dict[str, str]]
