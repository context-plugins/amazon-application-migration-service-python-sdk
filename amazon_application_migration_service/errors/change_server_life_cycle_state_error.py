from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.uninitialized_account_exception import UninitializedAccountException

ChangeServerLifeCycleStateErrorBody: TypeAlias = (
    UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _ChangeServerLifeCycleStateError:
    def map(self, status_code: int, content: bytes) -> ChangeServerLifeCycleStateErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


change_server_life_cycle_state_error_mapper: Final[
    ErrorMapper[ChangeServerLifeCycleStateErrorBody]
] = _ChangeServerLifeCycleStateError()
