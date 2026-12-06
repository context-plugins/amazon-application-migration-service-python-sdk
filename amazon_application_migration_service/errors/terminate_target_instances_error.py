from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.uninitialized_account_exception import UninitializedAccountException

TerminateTargetInstancesErrorBody: TypeAlias = UninitializedAccountException | ConflictException | RawError


@dataclass(frozen=True, slots=True)
class _TerminateTargetInstancesError:
    def map(self, status_code: int, content: bytes) -> TerminateTargetInstancesErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


terminate_target_instances_error_mapper: Final[
    ErrorMapper[TerminateTargetInstancesErrorBody]
] = _TerminateTargetInstancesError()
