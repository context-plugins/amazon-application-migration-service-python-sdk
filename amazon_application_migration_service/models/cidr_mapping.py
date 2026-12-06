from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CidrMapping(SdkBaseModel):
    original_cidr: str = Field(alias="originalCidr")
    """The original CIDR range in the source network."""

    updated_cidr: str = Field(alias="updatedCidr")
    """The updated CIDR range to use in the target network."""


class CidrMappingDict(TypedDict):
    original_cidr: str
    updated_cidr: str
