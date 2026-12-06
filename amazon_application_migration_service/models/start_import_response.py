from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_task import ImportTask, ImportTaskDict


class StartImportResponse(SdkBaseModel):
    import_task: Optional[ImportTask] = Field(default=UNSET, alias="importTask")


class StartImportResponseDict(TypedDict):
    import_task: NotRequired[ImportTaskDict]
