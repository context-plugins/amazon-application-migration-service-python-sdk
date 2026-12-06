from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .template_action_document import TemplateActionDocument, TemplateActionDocumentDict


class ListTemplateActionsResponse(SdkBaseModel):
    items: Optional[list[TemplateActionDocument]] = UNSET
    """List of template post migration custom actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned when listing template post migration custom actions."""


class ListTemplateActionsResponseDict(TypedDict):
    items: NotRequired[list[TemplateActionDocumentDict]]
    next_token: NotRequired[str]
