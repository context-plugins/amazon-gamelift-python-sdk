from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteContainerGroupDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteContainerGroupDefinitionError:
    def map(self, status_code: int, content: bytes) -> DeleteContainerGroupDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_container_group_definition_error_mapper: Final[
    ErrorMapper[DeleteContainerGroupDefinitionErrorBody]
] = _DeleteContainerGroupDefinitionError()
