from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_external_parameter import SsmExternalParameter, SsmExternalParameterDict


class SourceServerActionDocument(SdkBaseModel):
    action_id: Optional[str] = Field(default=UNSET, alias="actionID")
    """Source server post migration custom action ID."""

    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """Source server post migration custom action name."""

    document_identifier: Optional[str] = Field(default=UNSET, alias="documentIdentifier")
    """Source server post migration custom action document identifier."""

    order: Optional[int] = UNSET
    """Source server post migration custom action order."""

    document_version: Optional[str] = Field(default=UNSET, alias="documentVersion")
    """Source server post migration custom action document version."""

    active: Optional[bool] = UNSET
    """Source server post migration custom action active status."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """Source server post migration custom action timeout in seconds."""

    must_succeed_for_cutover: Optional[bool] = Field(default=UNSET, alias="mustSucceedForCutover")
    """Source server post migration custom action must succeed for cutover."""

    parameters: Optional[dict[str, Any]] = UNSET
    """Source server post migration custom action parameters."""

    external_parameters: Optional[dict[str, SsmExternalParameter]] = Field(default=UNSET, alias="externalParameters")
    """Source server post migration custom action external parameters."""

    description: Optional[str] = UNSET
    """Source server post migration custom action description."""

    category: Optional[str] = UNSET
    """Source server post migration custom action category."""


class SourceServerActionDocumentDict(TypedDict):
    action_id: NotRequired[str]
    action_name: NotRequired[str]
    document_identifier: NotRequired[str]
    order: NotRequired[int]
    document_version: NotRequired[str]
    active: NotRequired[bool]
    timeout_seconds: NotRequired[int]
    must_succeed_for_cutover: NotRequired[bool]
    parameters: NotRequired[dict[str, Any]]
    external_parameters: NotRequired[dict[str, SsmExternalParameterDict]]
    description: NotRequired[str]
    category: NotRequired[str]
