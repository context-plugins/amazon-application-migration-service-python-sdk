from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_server_connector_action import SourceServerConnectorAction, SourceServerConnectorActionDict


class UpdateSourceServerRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Update Source Server request account ID."""

    source_server_id: str = Field(alias="sourceServerID")
    """Update Source Server request source server ID."""

    connector_action: Optional[SourceServerConnectorAction] = Field(default=UNSET, alias="connectorAction")
    user_provided_id: Optional[str] = Field(default=UNSET, alias="userProvidedID")
    """Update Source Server request user provided ID."""

    fqdn_for_action_framework: Optional[str] = Field(default=UNSET, alias="fqdnForActionFramework")
    """Update Source Server request FQDN for action framework."""

    platform: Optional[str] = UNSET
    """Update Source Server request platform operating system."""


class UpdateSourceServerRequestDict(TypedDict):
    account_id: NotRequired[str]
    source_server_id: str
    connector_action: NotRequired[SourceServerConnectorActionDict]
    user_provided_id: NotRequired[str]
    fqdn_for_action_framework: NotRequired[str]
    platform: NotRequired[str]
