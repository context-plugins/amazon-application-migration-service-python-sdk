from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .life_cycle_last_test_finalized import LifeCycleLastTestFinalized, LifeCycleLastTestFinalizedDict
from .life_cycle_last_test_initiated import LifeCycleLastTestInitiated, LifeCycleLastTestInitiatedDict
from .life_cycle_last_test_reverted import LifeCycleLastTestReverted, LifeCycleLastTestRevertedDict


class LifeCycleLastTest(SdkBaseModel):
    initiated: Optional[LifeCycleLastTestInitiated] = UNSET
    reverted: Optional[LifeCycleLastTestReverted] = UNSET
    finalized: Optional[LifeCycleLastTestFinalized] = UNSET


class LifeCycleLastTestDict(TypedDict):
    initiated: NotRequired[LifeCycleLastTestInitiatedDict]
    reverted: NotRequired[LifeCycleLastTestRevertedDict]
    finalized: NotRequired[LifeCycleLastTestFinalizedDict]
