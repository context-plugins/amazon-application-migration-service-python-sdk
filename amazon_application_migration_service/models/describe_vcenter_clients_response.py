from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vcenter_client import VcenterClient, VcenterClientDict


class DescribeVcenterClientsResponse(SdkBaseModel):
    items: Optional[list[VcenterClient]] = UNSET
    """List of items returned by DescribeVcenterClients."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next pagination token returned from DescribeVcenterClients."""


class DescribeVcenterClientsResponseDict(TypedDict):
    items: NotRequired[list[VcenterClientDict]]
    next_token: NotRequired[str]
