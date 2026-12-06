from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLaunchConfigurationTemplatesRequest(SdkBaseModel):
    launch_configuration_template_ids: Optional[list[str]] = Field(
        default=UNSET, alias="launchConfigurationTemplateIDs"
    )
    """Request to filter Launch Configuration Templates list by Launch Configuration Template ID."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum results to be returned in DescribeLaunchConfigurationTemplates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next pagination token returned from DescribeLaunchConfigurationTemplates."""


class DescribeLaunchConfigurationTemplatesRequestDict(TypedDict):
    launch_configuration_template_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
