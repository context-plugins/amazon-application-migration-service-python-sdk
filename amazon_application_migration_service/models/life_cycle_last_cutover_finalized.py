from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifeCycleLastCutoverFinalized(SdkBaseModel):
    api_call_date_time: Optional[str] = Field(default=UNSET, alias="apiCallDateTime")
    """Lifecycle Cutover finalized date and time."""


class LifeCycleLastCutoverFinalizedDict(TypedDict):
    api_call_date_time: NotRequired[str]
