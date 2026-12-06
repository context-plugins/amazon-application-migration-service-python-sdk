from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Licensing(SdkBaseModel):
    os_byol: Optional[bool] = Field(default=UNSET, alias="osByol")
    """Configure BYOL OS licensing."""


class LicensingDict(TypedDict):
    os_byol: NotRequired[bool]
