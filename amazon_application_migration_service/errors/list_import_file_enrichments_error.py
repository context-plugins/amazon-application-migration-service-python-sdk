from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.validation_exception import ValidationException

ListImportFileEnrichmentsErrorBody: TypeAlias = ValidationException | RawError


@dataclass(frozen=True, slots=True)
class _ListImportFileEnrichmentsError:
    def map(self, status_code: int, content: bytes) -> ListImportFileEnrichmentsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case _:
                return RawError(status_code, content)


list_import_file_enrichments_error_mapper: Final[
    ErrorMapper[ListImportFileEnrichmentsErrorBody]
] = _ListImportFileEnrichmentsError()
