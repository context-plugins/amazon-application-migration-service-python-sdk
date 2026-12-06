from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_external_parameter import SsmExternalParameter, SsmExternalParameterDict


class PutSourceServerActionRequest(SdkBaseModel):
    source_server_id: str = Field(alias="sourceServerID")
    """Source server ID."""

    action_name: str = Field(alias="actionName")
    """Source server post migration custom action name."""

    document_identifier: str = Field(alias="documentIdentifier")
    """Source server post migration custom action document identifier."""

    order: int
    """Source server post migration custom action order."""

    action_id: str = Field(alias="actionID")
    """Source server post migration custom action ID."""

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

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Source server post migration custom account ID."""


class PutSourceServerActionRequestDict(TypedDict):
    source_server_id: str
    action_name: str
    document_identifier: str
    order: int
    action_id: str
    document_version: NotRequired[str]
    active: NotRequired[bool]
    timeout_seconds: NotRequired[int]
    must_succeed_for_cutover: NotRequired[bool]
    parameters: NotRequired[dict[str, Any]]
    external_parameters: NotRequired[dict[str, SsmExternalParameterDict]]
    description: NotRequired[str]
    category: NotRequired[str]
    account_id: NotRequired[str]
