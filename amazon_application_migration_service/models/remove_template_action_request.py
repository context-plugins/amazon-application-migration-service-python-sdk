from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTemplateActionRequest(SdkBaseModel):
    launch_configuration_template_id: str = Field(alias="launchConfigurationTemplateID")
    """Launch configuration template ID of the post migration custom action to remove."""

    action_id: str = Field(alias="actionID")
    """Template post migration custom action ID to remove."""


class RemoveTemplateActionRequestDict(TypedDict):
    launch_configuration_template_id: str
    action_id: str
