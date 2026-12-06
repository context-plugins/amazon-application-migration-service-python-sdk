from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.uninitialized_account_exception import UninitializedAccountException

CreateReplicationConfigurationTemplateErrorBody: TypeAlias = (
    UninitializedAccountException | AccessDeniedException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateReplicationConfigurationTemplateError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationConfigurationTemplateErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case _:
                return RawError(status_code, content)


create_replication_configuration_template_error_mapper: Final[
    ErrorMapper[CreateReplicationConfigurationTemplateErrorBody]
] = _CreateReplicationConfigurationTemplateError()
