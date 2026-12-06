from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_configuration_template import LaunchConfigurationTemplate, LaunchConfigurationTemplateDict


class DescribeLaunchConfigurationTemplatesResponse(SdkBaseModel):
    items: Optional[list[LaunchConfigurationTemplate]] = UNSET
    """List of items returned by DescribeLaunchConfigurationTemplates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next pagination token returned from DescribeLaunchConfigurationTemplates."""


class DescribeLaunchConfigurationTemplatesResponseDict(TypedDict):
    items: NotRequired[list[LaunchConfigurationTemplateDict]]
    next_token: NotRequired[str]
