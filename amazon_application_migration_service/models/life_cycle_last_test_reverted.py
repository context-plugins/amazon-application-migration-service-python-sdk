from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifeCycleLastTestReverted(SdkBaseModel):
    api_call_date_time: Optional[str] = Field(default=UNSET, alias="apiCallDateTime")
    """Lifecycle last Test reverted API call date and time."""


class LifeCycleLastTestRevertedDict(TypedDict):
    api_call_date_time: NotRequired[str]
