from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_external_parameter import SsmExternalParameter, SsmExternalParameterDict


class PutTemplateActionRequest(SdkBaseModel):
    launch_configuration_template_id: str = Field(alias="launchConfigurationTemplateID")
    """Launch configuration template ID."""

    action_name: str = Field(alias="actionName")
    """Template post migration custom action name."""

    document_identifier: str = Field(alias="documentIdentifier")
    """Template post migration custom action document identifier."""

    order: int
    """Template post migration custom action order."""

    action_id: str = Field(alias="actionID")
    """Template post migration custom action ID."""

    document_version: Optional[str] = Field(default=UNSET, alias="documentVersion")
    """Template post migration custom action document version."""

    active: Optional[bool] = UNSET
    """Template post migration custom action active status."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """Template post migration custom action timeout in seconds."""

    must_succeed_for_cutover: Optional[bool] = Field(default=UNSET, alias="mustSucceedForCutover")
    """Template post migration custom action must succeed for cutover."""

    parameters: Optional[dict[str, Any]] = UNSET
    """Template post migration custom action parameters."""

    operating_system: Optional[str] = Field(default=UNSET, alias="operatingSystem")
    """Operating system eligible for this template post migration custom action."""

    external_parameters: Optional[dict[str, SsmExternalParameter]] = Field(default=UNSET, alias="externalParameters")
    """Template post migration custom action external parameters."""

    description: Optional[str] = UNSET
    """Template post migration custom action description."""

    category: Optional[str] = UNSET
    """Template post migration custom action category."""


class PutTemplateActionRequestDict(TypedDict):
    launch_configuration_template_id: str
    action_name: str
    document_identifier: str
    order: int
    action_id: str
    document_version: NotRequired[str]
    active: NotRequired[bool]
    timeout_seconds: NotRequired[int]
    must_succeed_for_cutover: NotRequired[bool]
    parameters: NotRequired[dict[str, Any]]
    operating_system: NotRequired[str]
    external_parameters: NotRequired[dict[str, SsmExternalParameterDict]]
    description: NotRequired[str]
    category: NotRequired[str]
