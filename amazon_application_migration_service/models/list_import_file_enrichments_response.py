from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_file_enrichment import ImportFileEnrichment, ImportFileEnrichmentDict


class ListImportFileEnrichmentsResponse(SdkBaseModel):
    items: Optional[list[ImportFileEnrichment]] = UNSET
    """A list of import file enrichment jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListImportFileEnrichmentsResponseDict(TypedDict):
    items: NotRequired[list[ImportFileEnrichmentDict]]
    next_token: NotRequired[str]
