from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.resource_not_found_exception import ResourceNotFoundException

DeleteNetworkMigrationDefinitionErrorBody: TypeAlias = (
    AccessDeniedException | ResourceNotFoundException | ConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteNetworkMigrationDefinitionError:
    def map(self, status_code: int, content: bytes) -> DeleteNetworkMigrationDefinitionErrorBody:
        match status_code:
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


delete_network_migration_definition_error_mapper: Final[
    ErrorMapper[DeleteNetworkMigrationDefinitionErrorBody]
] = _DeleteNetworkMigrationDefinitionError()
