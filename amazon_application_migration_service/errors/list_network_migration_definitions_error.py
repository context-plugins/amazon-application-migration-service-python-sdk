from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException

ListNetworkMigrationDefinitionsErrorBody: TypeAlias = AccessDeniedException | RawError


@dataclass(frozen=True, slots=True)
class _ListNetworkMigrationDefinitionsError:
    def map(self, status_code: int, content: bytes) -> ListNetworkMigrationDefinitionsErrorBody:
        match status_code:
            case 403:
                return decode_json[AccessDeniedException](content)
            case _:
                return RawError(status_code, content)


list_network_migration_definitions_error_mapper: Final[
    ErrorMapper[ListNetworkMigrationDefinitionsErrorBody]
] = _ListNetworkMigrationDefinitionsError()
