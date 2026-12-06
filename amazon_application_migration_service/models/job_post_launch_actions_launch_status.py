from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_document import SsmDocument, SsmDocumentDict


class JobPostLaunchActionsLaunchStatus(SdkBaseModel):
    ssm_document: Optional[SsmDocument] = Field(default=UNSET, alias="ssmDocument")
    ssm_document_type: Optional[str] = Field(default=UNSET, alias="ssmDocumentType")
    """AWS Systems Manager Document type."""

    execution_id: Optional[str] = Field(default=UNSET, alias="executionID")
    """AWS Systems Manager Document's execution ID of the Job Post Launch Actions."""

    execution_status: Optional[str] = Field(default=UNSET, alias="executionStatus")
    """AWS Systems Manager Document's execution status."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """AWS Systems Manager Document's failure reason."""


class JobPostLaunchActionsLaunchStatusDict(TypedDict):
    ssm_document: NotRequired[SsmDocumentDict]
    ssm_document_type: NotRequired[str]
    execution_id: NotRequired[str]
    execution_status: NotRequired[str]
    failure_reason: NotRequired[str]
