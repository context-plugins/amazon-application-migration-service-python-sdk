from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_replication_initiation_step import DataReplicationInitiationStep, DataReplicationInitiationStepDict


class DataReplicationInitiation(SdkBaseModel):
    start_date_time: Optional[str] = Field(default=UNSET, alias="startDateTime")
    """Request to query data initiation start date and time."""

    next_attempt_date_time: Optional[str] = Field(default=UNSET, alias="nextAttemptDateTime")
    """Request to query next data initiation date and time."""

    steps: Optional[list[DataReplicationInitiationStep]] = UNSET
    """Request to query data initiation steps."""


class DataReplicationInitiationDict(TypedDict):
    start_date_time: NotRequired[str]
    next_attempt_date_time: NotRequired[str]
    steps: NotRequired[list[DataReplicationInitiationStepDict]]
