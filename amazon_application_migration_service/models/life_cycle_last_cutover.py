from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .life_cycle_last_cutover_finalized import LifeCycleLastCutoverFinalized, LifeCycleLastCutoverFinalizedDict
from .life_cycle_last_cutover_initiated import LifeCycleLastCutoverInitiated, LifeCycleLastCutoverInitiatedDict
from .life_cycle_last_cutover_reverted import LifeCycleLastCutoverReverted, LifeCycleLastCutoverRevertedDict


class LifeCycleLastCutover(SdkBaseModel):
    initiated: Optional[LifeCycleLastCutoverInitiated] = UNSET
    reverted: Optional[LifeCycleLastCutoverReverted] = UNSET
    finalized: Optional[LifeCycleLastCutoverFinalized] = UNSET


class LifeCycleLastCutoverDict(TypedDict):
    initiated: NotRequired[LifeCycleLastCutoverInitiatedDict]
    reverted: NotRequired[LifeCycleLastCutoverRevertedDict]
    finalized: NotRequired[LifeCycleLastCutoverFinalizedDict]
