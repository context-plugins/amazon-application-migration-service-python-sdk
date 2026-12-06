from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.uninitialized_account_exception import UninitializedAccountException

UpdateReplicationConfigurationErrorBody: TypeAlias = (
    UninitializedAccountException | AccessDeniedException | ResourceNotFoundException | ConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateReplicationConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateReplicationConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


update_replication_configuration_error_mapper: Final[
    ErrorMapper[UpdateReplicationConfigurationErrorBody]
] = _UpdateReplicationConfigurationError()
