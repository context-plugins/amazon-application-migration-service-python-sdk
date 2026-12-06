from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fsx_ontap_configuration import FsxOntapConfiguration, FsxOntapConfigurationDict


class StorageConfiguration(SdkBaseModel):
    storage_type: str = Field(alias="storageType")
    """Storage configuration storage type."""

    fsx_ontap_configuration: Optional[FsxOntapConfiguration] = Field(default=UNSET, alias="fsxOntapConfiguration")


class StorageConfigurationDict(TypedDict):
    storage_type: str
    fsx_ontap_configuration: NotRequired[FsxOntapConfigurationDict]
