from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.uninitialized_account_exception import UninitializedAccountException

StartExportErrorBody: TypeAlias = UninitializedAccountException | ServiceQuotaExceededException | RawError


@dataclass(frozen=True, slots=True)
class _StartExportError:
    def map(self, status_code: int, content: bytes) -> StartExportErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case _:
                return RawError(status_code, content)


start_export_error_mapper: Final[ErrorMapper[StartExportErrorBody]] = _StartExportError()
