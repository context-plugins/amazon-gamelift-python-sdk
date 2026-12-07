from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListContainerGroupDefinitionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListContainerGroupDefinitionsError:
    def map(self, status_code: int, content: bytes) -> ListContainerGroupDefinitionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_container_group_definitions_error_mapper: Final[
    ErrorMapper[ListContainerGroupDefinitionsErrorBody]
] = _ListContainerGroupDefinitionsError()
