from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .merge_operation import MergeOperation, MergeOperationDict
from .split_operation import SplitOperation, SplitOperationDict
from .update_operation import UpdateOperation, UpdateOperationDict


class OperationUnion(SdkBaseModel):
    """Exactly one member is set."""

    merge: Optional[MergeOperation] = UNSET
    split: Optional[SplitOperation] = UNSET
    delete: Optional[dict[str, Any]] = UNSET
    update: Optional[UpdateOperation] = UNSET


class OperationUnionDict(TypedDict):
    merge: NotRequired[MergeOperationDict]
    split: NotRequired[SplitOperationDict]
    delete: NotRequired[dict[str, Any]]
    update: NotRequired[UpdateOperationDict]
