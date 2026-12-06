from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_replication_info import DataReplicationInfo, DataReplicationInfoDict
from .launched_instance import LaunchedInstance, LaunchedInstanceDict
from .life_cycle import LifeCycle, LifeCycleDict
from .source_properties import SourceProperties, SourcePropertiesDict
from .source_server_connector_action import SourceServerConnectorAction, SourceServerConnectorActionDict


class SourceServer(SdkBaseModel):
    source_server_id: Optional[str] = Field(default=UNSET, alias="sourceServerID")
    """Source server ID."""

    arn: Optional[str] = UNSET
    """Source server ARN."""

    is_archived: Optional[bool] = Field(default=UNSET, alias="isArchived")
    """Source server archived status."""

    tags: Optional[dict[str, str]] = UNSET
    """Source server Tags."""

    launched_instance: Optional[LaunchedInstance] = Field(default=UNSET, alias="launchedInstance")
    data_replication_info: Optional[DataReplicationInfo] = Field(default=UNSET, alias="dataReplicationInfo")
    life_cycle: Optional[LifeCycle] = Field(default=UNSET, alias="lifeCycle")
    source_properties: Optional[SourceProperties] = Field(default=UNSET, alias="sourceProperties")
    replication_type: Optional[str] = Field(default=UNSET, alias="replicationType")
    """Source server replication type."""

    vcenter_client_id: Optional[str] = Field(default=UNSET, alias="vcenterClientID")
    """Source server vCenter client id."""

    application_id: Optional[str] = Field(default=UNSET, alias="applicationID")
    """Source server application ID."""

    user_provided_id: Optional[str] = Field(default=UNSET, alias="userProvidedID")
    """Source server user provided ID."""

    fqdn_for_action_framework: Optional[str] = Field(default=UNSET, alias="fqdnForActionFramework")
    """Source server fqdn for action framework."""

    connector_action: Optional[SourceServerConnectorAction] = Field(default=UNSET, alias="connectorAction")


class SourceServerDict(TypedDict):
    source_server_id: NotRequired[str]
    arn: NotRequired[str]
    is_archived: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    launched_instance: NotRequired[LaunchedInstanceDict]
    data_replication_info: NotRequired[DataReplicationInfoDict]
    life_cycle: NotRequired[LifeCycleDict]
    source_properties: NotRequired[SourcePropertiesDict]
    replication_type: NotRequired[str]
    vcenter_client_id: NotRequired[str]
    application_id: NotRequired[str]
    user_provided_id: NotRequired[str]
    fqdn_for_action_framework: NotRequired[str]
    connector_action: NotRequired[SourceServerConnectorActionDict]
