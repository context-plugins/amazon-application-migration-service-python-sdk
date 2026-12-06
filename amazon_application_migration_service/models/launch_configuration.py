from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .licensing import Licensing, LicensingDict
from .post_launch_actions import PostLaunchActions, PostLaunchActionsDict


class LaunchConfiguration(SdkBaseModel):
    source_server_id: Optional[str] = Field(default=UNSET, alias="sourceServerID")
    """Launch configuration Source Server ID."""

    name: Optional[str] = UNSET
    """Launch configuration name."""

    ec2_launch_template_id: Optional[str] = Field(default=UNSET, alias="ec2LaunchTemplateID")
    """Launch configuration EC2 Launch template ID."""

    launch_disposition: Optional[str] = Field(default=UNSET, alias="launchDisposition")
    """Launch disposition for launch configuration."""

    target_instance_type_right_sizing_method: Optional[str] = Field(
        default=UNSET, alias="targetInstanceTypeRightSizingMethod"
    )
    """Launch configuration Target instance type right sizing method."""

    copy_private_ip: Optional[bool] = Field(default=UNSET, alias="copyPrivateIp")
    """Copy Private IP during Launch Configuration."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="copyTags")
    """Copy Tags during Launch Configuration."""

    licensing: Optional[Licensing] = UNSET
    boot_mode: Optional[str] = Field(default=UNSET, alias="bootMode")
    """Launch configuration boot mode."""

    post_launch_actions: Optional[PostLaunchActions] = Field(default=UNSET, alias="postLaunchActions")
    enable_map_auto_tagging: Optional[bool] = Field(default=UNSET, alias="enableMapAutoTagging")
    """Enable map auto tagging."""

    map_auto_tagging_mpe_id: Optional[str] = Field(default=UNSET, alias="mapAutoTaggingMpeID")
    """Map auto tagging MPE ID."""


class LaunchConfigurationDict(TypedDict):
    source_server_id: NotRequired[str]
    name: NotRequired[str]
    ec2_launch_template_id: NotRequired[str]
    launch_disposition: NotRequired[str]
    target_instance_type_right_sizing_method: NotRequired[str]
    copy_private_ip: NotRequired[bool]
    copy_tags: NotRequired[bool]
    licensing: NotRequired[LicensingDict]
    boot_mode: NotRequired[str]
    post_launch_actions: NotRequired[PostLaunchActionsDict]
    enable_map_auto_tagging: NotRequired[bool]
    map_auto_tagging_mpe_id: NotRequired[str]
