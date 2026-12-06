from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListExportsRequestFilters(SdkBaseModel):
    export_ids: Optional[list[str]] = Field(default=UNSET, alias="exportIDs")
    """List exports request filters export ids."""


class ListExportsRequestFiltersDict(TypedDict):
    export_ids: NotRequired[list[str]]
