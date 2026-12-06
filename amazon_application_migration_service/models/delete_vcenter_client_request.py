from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVcenterClientRequest(SdkBaseModel):
    vcenter_client_id: str = Field(alias="vcenterClientID")
    """ID of resource to be deleted."""


class DeleteVcenterClientRequestDict(TypedDict):
    vcenter_client_id: str
