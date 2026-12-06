from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_analysis_result_source import (
    NetworkMigrationAnalysisResultSource,
    NetworkMigrationAnalysisResultSourceDict,
)
from .network_migration_analysis_result_target import (
    NetworkMigrationAnalysisResultTarget,
    NetworkMigrationAnalysisResultTargetDict,
)


class NetworkMigrationAnalysisResult(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobID")
    """The unique identifier of the analysis job that generated this result."""

    network_migration_execution_id: Optional[str] = Field(default=UNSET, alias="networkMigrationExecutionID")
    """The unique identifier of the network migration execution."""

    network_migration_definition_id: Optional[str] = Field(default=UNSET, alias="networkMigrationDefinitionID")
    """The unique identifier of the network migration definition."""

    analyzer_type: Optional[str] = Field(default=UNSET, alias="analyzerType")
    """The type of analyzer that generated this result."""

    source: Optional[NetworkMigrationAnalysisResultSource] = UNSET
    target: Optional[NetworkMigrationAnalysisResultTarget] = UNSET
    status: Optional[str] = UNSET
    """The status of the analysis result."""

    analysis_result: Optional[str] = Field(default=UNSET, alias="analysisResult")
    """The detailed analysis findings and recommendations."""


class NetworkMigrationAnalysisResultDict(TypedDict):
    job_id: NotRequired[str]
    network_migration_execution_id: NotRequired[str]
    network_migration_definition_id: NotRequired[str]
    analyzer_type: NotRequired[str]
    source: NotRequired[NetworkMigrationAnalysisResultSourceDict]
    target: NotRequired[NetworkMigrationAnalysisResultTargetDict]
    status: NotRequired[str]
    analysis_result: NotRequired[str]
