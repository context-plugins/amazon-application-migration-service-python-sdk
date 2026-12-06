from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Checksum(SdkBaseModel):
    encryption_algorithm: Optional[str] = Field(default=UNSET, alias="encryptionAlgorithm")
    """The encryption algorithm used to generate the checksum."""

    hash: Optional[str] = UNSET
    """The hash value of the checksum."""


class ChecksumDict(TypedDict):
    encryption_algorithm: NotRequired[str]
    hash: NotRequired[str]
