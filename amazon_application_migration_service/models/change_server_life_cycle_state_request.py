from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_server_life_cycle_state_source_server_lifecycle import (
    ChangeServerLifeCycleStateSourceServerLifecycle,
    ChangeServerLifeCycleStateSourceServerLifecycleDict,
)


class ChangeServerLifeCycleStateRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """The request to change the source server migration lifecycle state by source server ID."""

    life_cycle: ChangeServerLifeCycleStateSourceServerLifecycle = Field(alias="lifeCycle")
    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """The request to change the source server migration account ID."""


class ChangeServerLifeCycleStateRequestDict(TypedDict):
    source_server_id: str
    life_cycle: ChangeServerLifeCycleStateSourceServerLifecycleDict
    account_id: NotRequired[str]
