from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.validation_exception import ValidationException

CreateNetworkMigrationDefinitionErrorBody: TypeAlias = ValidationException | ServiceQuotaExceededException | RawError


@dataclass(frozen=True, slots=True)
class _CreateNetworkMigrationDefinitionError:
    def map(self, status_code: int, content: bytes) -> CreateNetworkMigrationDefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case _:
                return RawError(status_code, content)


create_network_migration_definition_error_mapper: Final[
    ErrorMapper[CreateNetworkMigrationDefinitionErrorBody]
] = _CreateNetworkMigrationDefinitionError()
