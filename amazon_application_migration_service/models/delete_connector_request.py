from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConnectorRequest(SdkBaseModel):
    connector_id: str = Field(alias="connectorID")
    """Delete Connector request connector ID."""


class DeleteConnectorRequestDict(TypedDict):
    connector_id: str
