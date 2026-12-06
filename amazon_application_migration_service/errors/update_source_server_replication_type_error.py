from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.uninitialized_account_exception import UninitializedAccountException

UpdateSourceServerReplicationTypeErrorBody: TypeAlias = (
    UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateSourceServerReplicationTypeError:
    def map(self, status_code: int, content: bytes) -> UpdateSourceServerReplicationTypeErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


update_source_server_replication_type_error_mapper: Final[
    ErrorMapper[UpdateSourceServerReplicationTypeErrorBody]
] = _UpdateSourceServerReplicationTypeError()
