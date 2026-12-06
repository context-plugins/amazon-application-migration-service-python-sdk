from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobLogEventData(SdkBaseModel):
    source_server_id: Optional[str] = Field(default=UNSET, alias="sourceServerID")
    """Job Event Source Server ID."""

    conversion_server_id: Optional[str] = Field(default=UNSET, alias="conversionServerID")
    """Job Event conversion Server ID."""

    target_instance_id: Optional[str] = Field(default=UNSET, alias="targetInstanceID")
    """Job Event Target instance ID."""

    raw_error: Optional[str] = Field(default=UNSET, alias="rawError")
    """Job error."""

    attempt_count: Optional[int] = Field(default=UNSET, alias="attemptCount")
    """Retries for this operation."""

    max_attempts_count: Optional[int] = Field(default=UNSET, alias="maxAttemptsCount")
    """The maximum number of retries that will be attempted if this operation failed."""


class JobLogEventDataDict(TypedDict):
    source_server_id: NotRequired[str]
    conversion_server_id: NotRequired[str]
    target_instance_id: NotRequired[str]
    raw_error: NotRequired[str]
    attempt_count: NotRequired[int]
    max_attempts_count: NotRequired[int]
