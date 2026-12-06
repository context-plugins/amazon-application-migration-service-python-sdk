from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .source_s3_configuration import SourceS3Configuration, SourceS3ConfigurationDict


class SourceConfiguration(SdkBaseModel):
    source_environment: str = Field(alias="sourceEnvironment")
    """The source environment type."""

    source_s3_configuration: SourceS3Configuration = Field(alias="sourceS3Configuration")


class SourceConfigurationDict(TypedDict):
    source_environment: str
    source_s3_configuration: SourceS3ConfigurationDict
