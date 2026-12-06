from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifeCycleLastCutoverReverted(SdkBaseModel):
    api_call_date_time: Optional[str] = Field(default=UNSET, alias="apiCallDateTime")
    """Lifecycle last Cutover reverted API call date time."""


class LifeCycleLastCutoverRevertedDict(TypedDict):
    api_call_date_time: NotRequired[str]
