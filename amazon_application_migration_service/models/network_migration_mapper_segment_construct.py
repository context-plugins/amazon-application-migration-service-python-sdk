from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkMigrationMapperSegmentConstruct(SdkBaseModel):
    construct_id: Optional[str] = Field(default=UNSET, alias="constructID")
    """The unique identifier of the construct."""

    construct_type: Optional[str] = Field(default=UNSET, alias="constructType")
    """The type of the construct, such as VPC, subnet, security group, or route table."""

    name: Optional[str] = UNSET
    """The name of the construct."""

    description: Optional[str] = UNSET
    """A description of the construct."""

    logical_id: Optional[str] = Field(default=UNSET, alias="logicalID")
    """The logical identifier for the construct in the infrastructure code."""

    excluded: Optional[bool] = UNSET
    """Whether this construct is excluded from the migration."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the construct was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the construct was last updated."""

    properties: Optional[dict[str, str]] = UNSET
    """The properties and configuration of the construct."""


class NetworkMigrationMapperSegmentConstructDict(TypedDict):
    construct_id: NotRequired[str]
    construct_type: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    logical_id: NotRequired[str]
    excluded: NotRequired[bool]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    properties: NotRequired[dict[str, str]]
