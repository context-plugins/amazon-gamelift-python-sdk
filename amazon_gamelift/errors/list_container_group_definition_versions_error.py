from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListContainerGroupDefinitionVersionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListContainerGroupDefinitionVersionsError:
    def map(self, status_code: int, content: bytes) -> ListContainerGroupDefinitionVersionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_container_group_definition_versions_error_mapper: Final[
    ErrorMapper[ListContainerGroupDefinitionVersionsErrorBody]
] = _ListContainerGroupDefinitionVersionsError()
