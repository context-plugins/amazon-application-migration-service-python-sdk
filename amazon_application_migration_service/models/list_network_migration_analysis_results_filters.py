from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListNetworkMigrationAnalysisResultsFilters(SdkBaseModel):
    vpc_ids: Optional[list[str]] = Field(default=UNSET, alias="vpcIDs")
    """A list of VPC IDs to filter results by."""


class ListNetworkMigrationAnalysisResultsFiltersDict(TypedDict):
    vpc_ids: NotRequired[list[str]]
