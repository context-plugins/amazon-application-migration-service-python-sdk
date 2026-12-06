from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_external_parameter import SsmExternalParameter, SsmExternalParameterDict


class SsmDocument(SdkBaseModel):
    action_name: str = Field(alias="actionName")
    """User-friendly name for the AWS Systems Manager Document."""

    ssm_document_name: str = Field(alias="ssmDocumentName")
    """AWS Systems Manager Document name or full ARN."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """AWS Systems Manager Document timeout seconds."""

    must_succeed_for_cutover: Optional[bool] = Field(default=UNSET, alias="mustSucceedForCutover")
    """If true, Cutover will not be enabled if the document has failed."""

    parameters: Optional[dict[str, Any]] = UNSET
    """AWS Systems Manager Document parameters."""

    external_parameters: Optional[dict[str, SsmExternalParameter]] = Field(default=UNSET, alias="externalParameters")
    """AWS Systems Manager Document external parameters."""


class SsmDocumentDict(TypedDict):
    action_name: str
    ssm_document_name: str
    timeout_seconds: NotRequired[int]
    must_succeed_for_cutover: NotRequired[bool]
    parameters: NotRequired[dict[str, Any]]
    external_parameters: NotRequired[dict[str, SsmExternalParameterDict]]
