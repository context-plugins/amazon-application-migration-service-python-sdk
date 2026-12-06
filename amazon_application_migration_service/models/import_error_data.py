from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportErrorData(SdkBaseModel):
    source_server_id: Optional[str] = Field(default=UNSET, alias="sourceServerID")
    """Import error data source server ID."""

    application_id: Optional[str] = Field(default=UNSET, alias="applicationID")
    """Import error data application ID."""

    wave_id: Optional[str] = Field(default=UNSET, alias="waveID")
    """Import error data wave id."""

    ec2_launch_template_id: Optional[str] = Field(default=UNSET, alias="ec2LaunchTemplateID")
    """Import error data ec2 LaunchTemplate ID."""

    row_number: Optional[int] = Field(default=UNSET, alias="rowNumber")
    """Import error data row number."""

    raw_error: Optional[str] = Field(default=UNSET, alias="rawError")
    """Import error data raw error."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountID")
    """Import error data source account ID."""


class ImportErrorDataDict(TypedDict):
    source_server_id: NotRequired[str]
    application_id: NotRequired[str]
    wave_id: NotRequired[str]
    ec2_launch_template_id: NotRequired[str]
    row_number: NotRequired[int]
    raw_error: NotRequired[str]
    account_id: NotRequired[str]
