from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeContainerGroupPortMappingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeContainerGroupPortMappingsError:
    def map(self, status_code: int, content: bytes) -> DescribeContainerGroupPortMappingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_container_group_port_mappings_error_mapper: Final[
    ErrorMapper[DescribeContainerGroupPortMappingsErrorBody]
] = _DescribeContainerGroupPortMappingsError()
