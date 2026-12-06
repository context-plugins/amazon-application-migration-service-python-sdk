from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSourceServersRequestFilters(SdkBaseModel):
    source_server_ids: Optional[list[str]] = Field(default=UNSET, alias="sourceServerIDs")
    """Request to filter Source Servers list by Source Server ID."""

    is_archived: Optional[bool] = Field(default=UNSET, alias="isArchived")
    """Request to filter Source Servers list by archived."""

    replication_types: Optional[list[str]] = Field(default=UNSET, alias="replicationTypes")
    """Request to filter Source Servers list by replication type."""

    life_cycle_states: Optional[list[str]] = Field(default=UNSET, alias="lifeCycleStates")
    """Request to filter Source Servers list by life cycle states."""

    application_ids: Optional[list[str]] = Field(default=UNSET, alias="applicationIDs")
    """Request to filter Source Servers list by application IDs."""


class DescribeSourceServersRequestFiltersDict(TypedDict):
    source_server_ids: NotRequired[list[str]]
    is_archived: NotRequired[bool]
    replication_types: NotRequired[list[str]]
    life_cycle_states: NotRequired[list[str]]
    application_ids: NotRequired[list[str]]
