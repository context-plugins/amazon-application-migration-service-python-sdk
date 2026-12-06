from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.uninitialized_account_exception import UninitializedAccountException

ListImportErrorsErrorBody: TypeAlias = UninitializedAccountException | RawError


@dataclass(frozen=True, slots=True)
class _ListImportErrorsError:
    def map(self, status_code: int, content: bytes) -> ListImportErrorsErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case _:
                return RawError(status_code, content)


list_import_errors_error_mapper: Final[ErrorMapper[ListImportErrorsErrorBody]] = _ListImportErrorsError()
