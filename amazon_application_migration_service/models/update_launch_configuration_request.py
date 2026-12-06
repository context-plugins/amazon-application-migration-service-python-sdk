from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .licensing import Licensing, LicensingDict
from .post_launch_actions import PostLaunchActions, PostLaunchActionsDict


class UpdateLaunchConfigurationRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Update Launch configuration by Source Server ID request."""

    name: Optional[str] = UNSET
    """Update Launch configuration name request."""

    launch_disposition: Optional[str] = Field(default=UNSET, alias="launchDisposition")
    """Update Launch configuration launch disposition request."""

    target_instance_type_right_sizing_method: Optional[str] = Field(
        default=UNSET, alias="targetInstanceTypeRightSizingMethod"
    )
    """Update Launch configuration Target instance right sizing request."""

    copy_private_ip: Optional[bool] = Field(default=UNSET, alias="copyPrivateIp")
    """Update Launch configuration copy Private IP request."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="copyTags")
    """Update Launch configuration copy Tags request."""

    licensing: Optional[Licensing] = UNSET
    boot_mode: Optional[str] = Field(default=UNSET, alias="bootMode")
    """Update Launch configuration boot mode request."""

    post_launch_actions: Optional[PostLaunchActions] = Field(default=UNSET, alias="postLaunchActions")
    enable_map_auto_tagging: Optional[bool] = Field(default=UNSET, alias="enableMapAutoTagging")
    """Enable map auto tagging."""

    map_auto_tagging_mpe_id: Optional[str] = Field(default=UNSET, alias="mapAutoTaggingMpeID")
    """Launch configuration map auto tagging MPE ID."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Update Launch configuration Account ID."""


class UpdateLaunchConfigurationRequestDict(TypedDict):
    source_server_id: str
    name: NotRequired[str]
    launch_disposition: NotRequired[str]
    target_instance_type_right_sizing_method: NotRequired[str]
    copy_private_ip: NotRequired[bool]
    copy_tags: NotRequired[bool]
    licensing: NotRequired[LicensingDict]
    boot_mode: NotRequired[str]
    post_launch_actions: NotRequired[PostLaunchActionsDict]
    enable_map_auto_tagging: NotRequired[bool]
    map_auto_tagging_mpe_id: NotRequired[str]
    account_id: NotRequired[str]
