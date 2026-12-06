from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .life_cycle_last_cutover import LifeCycleLastCutover, LifeCycleLastCutoverDict
from .life_cycle_last_test import LifeCycleLastTest, LifeCycleLastTestDict


class LifeCycle(SdkBaseModel):
    added_to_service_date_time: Optional[str] = Field(default=UNSET, alias="addedToServiceDateTime")
    """Lifecycle added to service date and time."""

    first_byte_date_time: Optional[str] = Field(default=UNSET, alias="firstByteDateTime")
    """Lifecycle replication initiation date and time."""

    elapsed_replication_duration: Optional[str] = Field(default=UNSET, alias="elapsedReplicationDuration")
    """Lifecycle elapsed time and duration."""

    last_seen_by_service_date_time: Optional[str] = Field(default=UNSET, alias="lastSeenByServiceDateTime")
    """Lifecycle last seen date and time."""

    last_test: Optional[LifeCycleLastTest] = Field(default=UNSET, alias="lastTest")
    last_cutover: Optional[LifeCycleLastCutover] = Field(default=UNSET, alias="lastCutover")
    state: Optional[str] = UNSET
    """Lifecycle state."""


class LifeCycleDict(TypedDict):
    added_to_service_date_time: NotRequired[str]
    first_byte_date_time: NotRequired[str]
    elapsed_replication_duration: NotRequired[str]
    last_seen_by_service_date_time: NotRequired[str]
    last_test: NotRequired[LifeCycleLastTestDict]
    last_cutover: NotRequired[LifeCycleLastCutoverDict]
    state: NotRequired[str]
