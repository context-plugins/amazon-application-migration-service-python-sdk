from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.uninitialized_account_exception import UninitializedAccountException

StartTestErrorBody: TypeAlias = UninitializedAccountException | ConflictException | RawError


@dataclass(frozen=True, slots=True)
class _StartTestError:
    def map(self, status_code: int, content: bytes) -> StartTestErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


start_test_error_mapper: Final[ErrorMapper[StartTestErrorBody]] = _StartTestError()
