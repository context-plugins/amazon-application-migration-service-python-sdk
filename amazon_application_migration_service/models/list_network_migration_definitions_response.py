from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_definition_summary import (
    NetworkMigrationDefinitionSummary,
    NetworkMigrationDefinitionSummaryDict,
)


class ListNetworkMigrationDefinitionsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationDefinitionSummary]] = UNSET
    """A list of network migration definition summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationDefinitionsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationDefinitionSummaryDict]]
    next_token: NotRequired[str]
