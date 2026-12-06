from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SplitConstruct(SdkBaseModel):
    cidr_block: Optional[str] = Field(default=UNSET, alias="cidrBlock")
    """The CIDR block for the split construct."""


class SplitConstructDict(TypedDict):
    cidr_block: NotRequired[str]
