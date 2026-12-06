from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.uninitialized_account_exception import UninitializedAccountException

StartCutoverErrorBody: TypeAlias = UninitializedAccountException | ConflictException | RawError


@dataclass(frozen=True, slots=True)
class _StartCutoverError:
    def map(self, status_code: int, content: bytes) -> StartCutoverErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


start_cutover_error_mapper: Final[ErrorMapper[StartCutoverErrorBody]] = _StartCutoverError()
