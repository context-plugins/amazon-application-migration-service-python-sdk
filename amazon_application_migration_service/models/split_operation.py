from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .split_construct import SplitConstruct, SplitConstructDict


class SplitOperation(SdkBaseModel):
    split_constructs: Optional[list[SplitConstruct]] = Field(default=UNSET, alias="splitConstructs")
    """The list of split targets with their CIDR blocks."""


class SplitOperationDict(TypedDict):
    split_constructs: NotRequired[list[SplitConstructDict]]
