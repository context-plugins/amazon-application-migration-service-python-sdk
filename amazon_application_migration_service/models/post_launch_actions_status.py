from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_post_launch_actions_launch_status import (
    JobPostLaunchActionsLaunchStatus,
    JobPostLaunchActionsLaunchStatusDict,
)


class PostLaunchActionsStatus(SdkBaseModel):
    ssm_agent_discovery_datetime: Optional[str] = Field(default=UNSET, alias="ssmAgentDiscoveryDatetime")
    """Time where the AWS Systems Manager was detected as running on the Test or Cutover instance."""

    post_launch_actions_launch_status_list: Optional[list[JobPostLaunchActionsLaunchStatus]] = Field(
        default=UNSET, alias="postLaunchActionsLaunchStatusList"
    )
    """List of Post Launch Action status."""


class PostLaunchActionsStatusDict(TypedDict):
    ssm_agent_discovery_datetime: NotRequired[str]
    post_launch_actions_launch_status_list: NotRequired[list[JobPostLaunchActionsLaunchStatusDict]]
