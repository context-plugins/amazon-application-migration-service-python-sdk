from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_disk_conf import LaunchTemplateDiskConf, LaunchTemplateDiskConfDict
from .licensing import Licensing, LicensingDict
from .post_launch_actions import PostLaunchActions, PostLaunchActionsDict


class LaunchConfigurationTemplate(SdkBaseModel):
    launch_configuration_template_id: str = Field(alias="launchConfigurationTemplateID")
    """ID of the Launch Configuration Template."""

    arn: Optional[str] = UNSET
    """ARN of the Launch Configuration Template."""

    post_launch_actions: Optional[PostLaunchActions] = Field(default=UNSET, alias="postLaunchActions")
    enable_map_auto_tagging: Optional[bool] = Field(default=UNSET, alias="enableMapAutoTagging")
    """Enable map auto tagging."""

    map_auto_tagging_mpe_id: Optional[str] = Field(default=UNSET, alias="mapAutoTaggingMpeID")
    """Launch configuration template map auto tagging MPE ID."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags of the Launch Configuration Template."""

    ec2_launch_template_id: Optional[str] = Field(default=UNSET, alias="ec2LaunchTemplateID")
    """EC2 launch template ID."""

    launch_disposition: Optional[str] = Field(default=UNSET, alias="launchDisposition")
    """Launch disposition."""

    target_instance_type_right_sizing_method: Optional[str] = Field(
        default=UNSET, alias="targetInstanceTypeRightSizingMethod"
    )
    """Target instance type right-sizing method."""

    copy_private_ip: Optional[bool] = Field(default=UNSET, alias="copyPrivateIp")
    """Copy private Ip."""

    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="associatePublicIpAddress")
    """Associate public Ip address."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="copyTags")
    """Copy tags."""

    licensing: Optional[Licensing] = UNSET
    boot_mode: Optional[str] = Field(default=UNSET, alias="bootMode")
    """Launch configuration template boot mode."""

    small_volume_max_size: Optional[int] = Field(default=UNSET, alias="smallVolumeMaxSize")
    """Small volume maximum size."""

    small_volume_conf: Optional[LaunchTemplateDiskConf] = Field(default=UNSET, alias="smallVolumeConf")
    large_volume_conf: Optional[LaunchTemplateDiskConf] = Field(default=UNSET, alias="largeVolumeConf")
    enable_parameters_encryption: Optional[bool] = Field(default=UNSET, alias="enableParametersEncryption")
    """Enable parameters encryption."""

    parameters_encryption_key: Optional[str] = Field(default=UNSET, alias="parametersEncryptionKey")
    """Parameters encryption key."""


class LaunchConfigurationTemplateDict(TypedDict):
    launch_configuration_template_id: str
    arn: NotRequired[str]
    post_launch_actions: NotRequired[PostLaunchActionsDict]
    enable_map_auto_tagging: NotRequired[bool]
    map_auto_tagging_mpe_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    ec2_launch_template_id: NotRequired[str]
    launch_disposition: NotRequired[str]
    target_instance_type_right_sizing_method: NotRequired[str]
    copy_private_ip: NotRequired[bool]
    associate_public_ip_address: NotRequired[bool]
    copy_tags: NotRequired[bool]
    licensing: NotRequired[LicensingDict]
    boot_mode: NotRequired[str]
    small_volume_max_size: NotRequired[int]
    small_volume_conf: NotRequired[LaunchTemplateDiskConfDict]
    large_volume_conf: NotRequired[LaunchTemplateDiskConfDict]
    enable_parameters_encryption: NotRequired[bool]
    parameters_encryption_key: NotRequired[str]
