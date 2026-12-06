from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListImportsRequestFilters(SdkBaseModel):
    import_ids: Optional[list[str]] = Field(default=UNSET, alias="importIDs")
    """List imports request filters import IDs."""


class ListImportsRequestFiltersDict(TypedDict):
    import_ids: NotRequired[list[str]]
