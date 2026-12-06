from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UninitializedAccountExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET


class UninitializedAccountExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
