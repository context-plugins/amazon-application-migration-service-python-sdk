from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FsxOntapConfiguration(SdkBaseModel):
    storage_virtual_machine_id: str = Field(alias="storageVirtualMachineId")
    """FSx ONTAP configuration storage virtual machine ID."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """FSx ONTAP configuration credentials secret ARN."""


class FsxOntapConfigurationDict(TypedDict):
    storage_virtual_machine_id: str
    credentials_secret_arn: str
