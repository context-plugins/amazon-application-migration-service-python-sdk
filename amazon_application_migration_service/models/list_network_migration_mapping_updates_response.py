from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_mapping_update_job_details import (
    NetworkMigrationMappingUpdateJobDetails,
    NetworkMigrationMappingUpdateJobDetailsDict,
)


class ListNetworkMigrationMappingUpdatesResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationMappingUpdateJobDetails]] = UNSET
    """A list of mapping update job details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationMappingUpdatesResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationMappingUpdateJobDetailsDict]]
    next_token: NotRequired[str]
