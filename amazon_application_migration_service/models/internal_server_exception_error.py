from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerExceptionError(SdkBaseModel):
    message: str
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The server encountered an unexpected condition that prevented it from fulfilling the request. The request will be
    retried again after x seconds."""


class InternalServerExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
