from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .template_actions_request_filters import TemplateActionsRequestFilters, TemplateActionsRequestFiltersDict


class ListTemplateActionsRequest(SdkBaseModel):
    launch_configuration_template_id: str = Field(alias="launchConfigurationTemplateID")
    """Launch configuration template ID."""

    filters: Optional[TemplateActionsRequestFilters] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum amount of items to return when listing template post migration custom actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token to use when listing template post migration custom actions."""


class ListTemplateActionsRequestDict(TypedDict):
    launch_configuration_template_id: str
    filters: NotRequired[TemplateActionsRequestFiltersDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
