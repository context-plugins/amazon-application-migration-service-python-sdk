from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifeCycleLastTestFinalized(SdkBaseModel):
    api_call_date_time: Optional[str] = Field(default=UNSET, alias="apiCallDateTime")
    """Lifecycle Test finalized API call date and time."""


class LifeCycleLastTestFinalizedDict(TypedDict):
    api_call_date_time: NotRequired[str]
