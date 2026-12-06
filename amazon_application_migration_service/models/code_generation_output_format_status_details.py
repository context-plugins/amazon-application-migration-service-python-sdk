from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeGenerationOutputFormatStatusDetails(SdkBaseModel):
    status: Optional[str] = UNSET
    """The status of the code generation for this output format."""

    status_detail_list: Optional[str] = Field(default=UNSET, alias="statusDetailList")
    """A list of detailed status information for the code generation."""


class CodeGenerationOutputFormatStatusDetailsDict(TypedDict):
    status: NotRequired[str]
    status_detail_list: NotRequired[str]
