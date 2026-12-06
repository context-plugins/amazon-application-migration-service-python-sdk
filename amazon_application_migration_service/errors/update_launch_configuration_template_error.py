from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.uninitialized_account_exception import UninitializedAccountException

UpdateLaunchConfigurationTemplateErrorBody: TypeAlias = (
    UninitializedAccountException | AccessDeniedException | ResourceNotFoundException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateLaunchConfigurationTemplateError:
    def map(self, status_code: int, content: bytes) -> UpdateLaunchConfigurationTemplateErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


update_launch_configuration_template_error_mapper: Final[
    ErrorMapper[UpdateLaunchConfigurationTemplateErrorBody]
] = _UpdateLaunchConfigurationTemplateError()
