from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .merge_construct import MergeConstruct, MergeConstructDict


class MergeOperation(SdkBaseModel):
    merge_constructs: Optional[list[MergeConstruct]] = Field(default=UNSET, alias="mergeConstructs")
    """The list of constructs to merge into the target."""


class MergeOperationDict(TypedDict):
    merge_constructs: NotRequired[list[MergeConstructDict]]
