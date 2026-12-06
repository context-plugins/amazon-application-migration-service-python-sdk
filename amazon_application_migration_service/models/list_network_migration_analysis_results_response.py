from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_analysis_result import NetworkMigrationAnalysisResult, NetworkMigrationAnalysisResultDict


class ListNetworkMigrationAnalysisResultsResponse(SdkBaseModel):
    items: Optional[list[NetworkMigrationAnalysisResult]] = UNSET
    """A list of network migration analysis results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListNetworkMigrationAnalysisResultsResponseDict(TypedDict):
    items: NotRequired[list[NetworkMigrationAnalysisResultDict]]
    next_token: NotRequired[str]
