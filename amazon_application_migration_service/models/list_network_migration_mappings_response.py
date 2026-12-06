from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_mapping_job_details import (
    NetworkMigrationMappingJobDetails,
    NetworkMigrationMappingJobDetailsDict,
)


class ListNetworkMigrationMappingsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationMappingJobDetails]] = UNSET
    """A list of network migration mapping job details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationMappingsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationMappingJobDetailsDict]]
    next_token: NotRequired[str]
