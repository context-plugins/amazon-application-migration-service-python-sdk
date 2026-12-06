from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SsmParameterStoreParameter(SdkBaseModel):
    parameter_type: str = Field(alias="parameterType")
    """AWS Systems Manager Parameter Store parameter type."""

    parameter_name: str = Field(alias="parameterName")
    """AWS Systems Manager Parameter Store parameter name."""


class SsmParameterStoreParameterDict(TypedDict):
    parameter_type: str
    parameter_name: str
