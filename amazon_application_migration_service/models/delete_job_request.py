from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteJobRequest(SdkBaseModel):
    job_id: str = Field(alias="jobID")
    """Request to delete Job from service by Job ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Request to delete Job from service by Account ID."""


class DeleteJobRequestDict(TypedDict):
    job_id: str
    account_id: NotRequired[str]
