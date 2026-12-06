from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeReplicationConfigurationTemplatesRequest(SdkBaseModel):
    replication_configuration_template_ids: Optional[list[str]] = Field(
        default=UNSET, alias="replicationConfigurationTemplateIDs"
    )
    """Request to describe Replication Configuration template by template IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Request to describe Replication Configuration template by max results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Request to describe Replication Configuration template by next token."""


class DescribeReplicationConfigurationTemplatesRequestDict(TypedDict):
    replication_configuration_template_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
