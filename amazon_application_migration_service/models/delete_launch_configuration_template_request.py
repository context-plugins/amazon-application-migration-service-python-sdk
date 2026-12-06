from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLaunchConfigurationTemplateRequest(SdkBaseModel):
    launch_configuration_template_id: str = Field(alias="launchConfigurationTemplateID")
    """ID of resource to be deleted."""


class DeleteLaunchConfigurationTemplateRequestDict(TypedDict):
    launch_configuration_template_id: str
