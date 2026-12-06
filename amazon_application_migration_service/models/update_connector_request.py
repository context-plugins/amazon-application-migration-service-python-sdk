from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_ssm_command_config import ConnectorSsmCommandConfig, ConnectorSsmCommandConfigDict


class UpdateConnectorRequest(SdkBaseModel):
    connector_id: str = Field(alias="connectorID")
    """Update Connector request connector ID."""

    name: Optional[str] = UNSET
    """Update Connector request name."""

    ssm_command_config: Optional[ConnectorSsmCommandConfig] = Field(default=UNSET, alias="ssmCommandConfig")


class UpdateConnectorRequestDict(TypedDict):
    connector_id: str
    name: NotRequired[str]
    ssm_command_config: NotRequired[ConnectorSsmCommandConfigDict]
