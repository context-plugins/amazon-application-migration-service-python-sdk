from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportErrorData(SdkBaseModel):
    raw_error: Optional[str] = Field(default=UNSET, alias="rawError")
    """Export errors data raw error."""


class ExportErrorDataDict(TypedDict):
    raw_error: NotRequired[str]
