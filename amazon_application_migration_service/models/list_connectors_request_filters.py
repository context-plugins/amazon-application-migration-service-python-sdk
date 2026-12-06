from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListConnectorsRequestFilters(SdkBaseModel):
    connector_ids: Optional[list[str]] = Field(default=UNSET, alias="connectorIDs")
    """List Connectors Request Filters connector IDs."""


class ListConnectorsRequestFiltersDict(TypedDict):
    connector_ids: NotRequired[list[str]]
