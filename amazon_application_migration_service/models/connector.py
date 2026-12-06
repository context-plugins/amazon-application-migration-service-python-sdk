from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_ssm_command_config import ConnectorSsmCommandConfig, ConnectorSsmCommandConfigDict


class Connector(SdkBaseModel):
    connector_id: Optional[str] = Field(default=UNSET, alias="connectorID")
    """Connector ID."""

    name: Optional[str] = UNSET
    """Connector name."""

    ssm_instance_id: Optional[str] = Field(default=UNSET, alias="ssmInstanceID")
    """Connector SSM instance ID."""

    arn: Optional[str] = UNSET
    """Connector arn."""

    tags: Optional[dict[str, str]] = UNSET
    """Connector tags."""

    ssm_command_config: Optional[ConnectorSsmCommandConfig] = Field(default=UNSET, alias="ssmCommandConfig")


class ConnectorDict(TypedDict):
    connector_id: NotRequired[str]
    name: NotRequired[str]
    ssm_instance_id: NotRequired[str]
    arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    ssm_command_config: NotRequired[ConnectorSsmCommandConfigDict]
