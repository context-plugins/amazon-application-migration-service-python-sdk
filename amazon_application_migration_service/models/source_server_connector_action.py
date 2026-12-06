from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceServerConnectorAction(SdkBaseModel):
    credentials_secret_arn: Optional[str] = Field(default=UNSET, alias="credentialsSecretArn")
    """Source Server connector action credentials secret arn."""

    connector_arn: Optional[str] = Field(default=UNSET, alias="connectorArn")
    """Source Server connector action connector arn."""


class SourceServerConnectorActionDict(TypedDict):
    credentials_secret_arn: NotRequired[str]
    connector_arn: NotRequired[str]
