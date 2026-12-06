from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataReplicationInitiationStep(SdkBaseModel):
    name: Optional[str] = UNSET
    """Request to query data initiation step name."""

    status: Optional[str] = UNSET
    """Request to query data initiation status."""


class DataReplicationInitiationStepDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
