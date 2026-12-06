from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ChangeServerLifeCycleStateSourceServerLifecycle(SdkBaseModel):
    state: str
    """The request to change the source server migration lifecycle state."""


class ChangeServerLifeCycleStateSourceServerLifecycleDict(TypedDict):
    state: str
