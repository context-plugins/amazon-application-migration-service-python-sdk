from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Os(SdkBaseModel):
    full_string: Optional[str] = Field(default=UNSET, alias="fullString")
    """OS full string."""


class OsDict(TypedDict):
    full_string: NotRequired[str]
