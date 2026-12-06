from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .post_launch_actions_status import PostLaunchActionsStatus, PostLaunchActionsStatusDict


class ParticipatingServer(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Participating server Source Server ID."""

    launch_status: Optional[str] = Field(default=UNSET, alias="launchStatus")
    """Participating server launch status."""

    launched_ec2_instance_id: Optional[str] = Field(default=UNSET, alias="launchedEc2InstanceID")
    """Participating server's launched ec2 instance ID."""

    post_launch_actions_status: Optional[PostLaunchActionsStatus] = Field(
        default=UNSET, alias="postLaunchActionsStatus"
    )


class ParticipatingServerDict(TypedDict):
    source_server_id: str
    launch_status: NotRequired[str]
    launched_ec2_instance_id: NotRequired[str]
    post_launch_actions_status: NotRequired[PostLaunchActionsStatusDict]
