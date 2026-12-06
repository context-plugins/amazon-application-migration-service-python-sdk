from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.uninitialized_account_exception import UninitializedAccountException

DescribeVcenterClientsErrorBody: TypeAlias = UninitializedAccountException | ResourceNotFoundException | RawError


@dataclass(frozen=True, slots=True)
class _DescribeVcenterClientsError:
    def map(self, status_code: int, content: bytes) -> DescribeVcenterClientsErrorBody:
        match status_code:
            case 400:
                return decode_json[UninitializedAccountException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case _:
                return RawError(status_code, content)


describe_vcenter_clients_error_mapper: Final[
    ErrorMapper[DescribeVcenterClientsErrorBody]
] = _DescribeVcenterClientsError()
