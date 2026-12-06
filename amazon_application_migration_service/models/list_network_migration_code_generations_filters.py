from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListNetworkMigrationCodeGenerationsFilters(SdkBaseModel):
    job_ids: Optional[list[str]] = Field(default=UNSET, alias="jobIDs")
    """A list of job IDs to filter by."""


class ListNetworkMigrationCodeGenerationsFiltersDict(TypedDict):
    job_ids: NotRequired[list[str]]
