from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeContainerGroupDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeContainerGroupDefinitionError:
    def map(self, status_code: int, content: bytes) -> DescribeContainerGroupDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_container_group_definition_error_mapper: Final[
    ErrorMapper[DescribeContainerGroupDefinitionErrorBody]
] = _DescribeContainerGroupDefinitionError()
