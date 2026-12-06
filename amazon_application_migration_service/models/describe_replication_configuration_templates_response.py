from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_configuration_template import ReplicationConfigurationTemplate, ReplicationConfigurationTemplateDict


class DescribeReplicationConfigurationTemplatesResponse(SdkBaseModel):
    items: Optional[list[ReplicationConfigurationTemplate]] = UNSET
    """Request to describe Replication Configuration template by items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to describe Replication Configuration template by next token."""


class DescribeReplicationConfigurationTemplatesResponseDict(TypedDict):
    items: NotRequired[list[ReplicationConfigurationTemplateDict]]
    next_token: NotRequired[str]
