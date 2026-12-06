from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationConfigurationTemplateRequest(SdkBaseModel):
    replication_configuration_template_id: str = Field(alias="replicationConfigurationTemplateID")
    """Request to delete Replication Configuration Template from service by Replication Configuration Template ID."""


class DeleteReplicationConfigurationTemplateRequestDict(TypedDict):
    replication_configuration_template_id: str
