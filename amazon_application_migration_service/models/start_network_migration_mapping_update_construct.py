from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation_union import OperationUnion, OperationUnionDict


class StartNetworkMigrationMappingUpdateConstruct(SdkBaseModel):
    segment_id: str = Field(alias="segmentID")
    """The ID of the segment containing the construct."""

    construct_id: str = Field(alias="constructID")
    """The ID of the construct to update."""

    construct_type: str = Field(alias="constructType")
    """The type of the construct."""

    operation: Optional[OperationUnion] = UNSET
    """Exactly one member is set."""


class StartNetworkMigrationMappingUpdateConstructDict(TypedDict):
    segment_id: str
    construct_id: str
    construct_type: str
    operation: NotRequired[OperationUnionDict]
