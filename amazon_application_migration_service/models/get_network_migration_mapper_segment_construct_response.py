from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_migration_mapper_segment_construct import (
    NetworkMigrationMapperSegmentConstruct,
    NetworkMigrationMapperSegmentConstructDict,
)


class GetNetworkMigrationMapperSegmentConstructResponse(SdkBaseModel):
    construct_value: Optional[NetworkMigrationMapperSegmentConstruct] = Field(default=UNSET, alias="construct")


class GetNetworkMigrationMapperSegmentConstructResponseDict(TypedDict):
    construct_value: NotRequired[NetworkMigrationMapperSegmentConstructDict]
