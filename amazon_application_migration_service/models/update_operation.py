from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateOperation(SdkBaseModel):
    name: Optional[str] = UNSET
    """The updated name for the construct."""

    excluded: Optional[bool] = UNSET
    """Whether to exclude this construct from the migration."""

    properties: Optional[dict[str, str]] = UNSET
    """The properties to update on the construct."""


class UpdateOperationDict(TypedDict):
    name: NotRequired[str]
    excluded: NotRequired[bool]
    properties: NotRequired[dict[str, str]]
