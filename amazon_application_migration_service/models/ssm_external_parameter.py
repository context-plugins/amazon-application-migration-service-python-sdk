from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SsmExternalParameter(SdkBaseModel):
    """Exactly one member is set."""

    dynamic_path: Optional[str] = Field(default=UNSET, alias="dynamicPath")
    """AWS Systems Manager Document external parameters dynamic path."""


class SsmExternalParameterDict(TypedDict):
    dynamic_path: NotRequired[str]
