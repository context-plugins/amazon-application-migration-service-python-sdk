from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class StartCutoverResponse(SdkBaseModel):
    job: Optional[Job] = UNSET


class StartCutoverResponseDict(TypedDict):
    job: NotRequired[JobDict]
