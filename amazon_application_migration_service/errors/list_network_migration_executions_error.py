from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.resource_not_found_exception import ResourceNotFoundException

ListNetworkMigrationExecutionsErrorBody: TypeAlias = AccessDeniedException | ResourceNotFoundException | RawError


@dataclass(frozen=True, slots=True)
class _ListNetworkMigrationExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListNetworkMigrationExecutionsErrorBody:
        match status_code:
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


list_network_migration_executions_error_mapper: Final[
    ErrorMapper[ListNetworkMigrationExecutionsErrorBody]
] = _ListNetworkMigrationExecutionsError()
