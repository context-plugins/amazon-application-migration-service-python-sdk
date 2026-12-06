from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_code_generation_job_details import (
    NetworkMigrationCodeGenerationJobDetails,
    NetworkMigrationCodeGenerationJobDetailsDict,
)


class ListNetworkMigrationCodeGenerationsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationCodeGenerationJobDetails]] = UNSET
    """A list of network migration code generation job details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationCodeGenerationsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationCodeGenerationJobDetailsDict]]
    next_token: NotRequired[str]
