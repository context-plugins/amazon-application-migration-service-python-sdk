from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task import ExportTask, ExportTaskDict


class StartExportResponse(SdkBaseModel):
    export_task: Optional[ExportTask] = Field(default=UNSET, alias="exportTask")


class StartExportResponseDict(TypedDict):
    export_task: NotRequired[ExportTaskDict]
