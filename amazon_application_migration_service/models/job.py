from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participating_server import ParticipatingServer, ParticipatingServerDict


class Job(SdkBaseModel):
    job_id: str = Field(alias="jobID")
    """Job ID."""

    arn: Optional[str] = UNSET
    """the ARN of the specific Job."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Job type."""

    initiated_by: Optional[str] = Field(default=UNSET, alias="initiatedBy")
    """Job initiated by field."""

    creation_date_time: Optional[str] = Field(default=UNSET, alias="creationDateTime")
    """Job creation time."""

    end_date_time: Optional[str] = Field(default=UNSET, alias="endDateTime")
    """Job end time."""

    status: Optional[str] = UNSET
    """Job status."""

    participating_servers: Optional[list[ParticipatingServer]] = Field(default=UNSET, alias="participatingServers")
    """Servers participating in a specific Job."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags associated with specific Job."""


class JobDict(TypedDict):
    job_id: str
    arn: NotRequired[str]
    type_: NotRequired[str]
    initiated_by: NotRequired[str]
    creation_date_time: NotRequired[str]
    end_date_time: NotRequired[str]
    status: NotRequired[str]
    participating_servers: NotRequired[list[ParticipatingServerDict]]
    tags: NotRequired[dict[str, str]]
