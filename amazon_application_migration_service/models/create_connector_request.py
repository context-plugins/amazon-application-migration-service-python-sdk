from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_ssm_command_config import ConnectorSsmCommandConfig, ConnectorSsmCommandConfigDict


class CreateConnectorRequest(SdkBaseModel):
    name: str
    """Create Connector request name."""

    ssm_instance_id: str = Field(alias="ssmInstanceID")
    """Create Connector request SSM instance ID."""

    tags: Optional[dict[str, str]] = UNSET
    """Create Connector request tags."""

    ssm_command_config: Optional[ConnectorSsmCommandConfig] = Field(default=UNSET, alias="ssmCommandConfig")


class CreateConnectorRequestDict(TypedDict):
    name: str
    ssm_instance_id: str
    tags: NotRequired[dict[str, str]]
    ssm_command_config: NotRequired[ConnectorSsmCommandConfigDict]
