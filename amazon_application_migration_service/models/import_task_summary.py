from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_task_summary_applications import ImportTaskSummaryApplications, ImportTaskSummaryApplicationsDict
from .import_task_summary_servers import ImportTaskSummaryServers, ImportTaskSummaryServersDict
from .import_task_summary_waves import ImportTaskSummaryWaves, ImportTaskSummaryWavesDict


class ImportTaskSummary(SdkBaseModel):
    waves: Optional[ImportTaskSummaryWaves] = UNSET
    applications: Optional[ImportTaskSummaryApplications] = UNSET
    servers: Optional[ImportTaskSummaryServers] = UNSET


class ImportTaskSummaryDict(TypedDict):
    waves: NotRequired[ImportTaskSummaryWavesDict]
    applications: NotRequired[ImportTaskSummaryApplicationsDict]
    servers: NotRequired[ImportTaskSummaryServersDict]
