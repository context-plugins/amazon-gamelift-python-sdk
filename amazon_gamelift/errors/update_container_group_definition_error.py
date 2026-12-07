from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateContainerGroupDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateContainerGroupDefinitionError:
    def map(self, status_code: int, content: bytes) -> UpdateContainerGroupDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_container_group_definition_error_mapper: Final[
    ErrorMapper[UpdateContainerGroupDefinitionErrorBody]
] = _UpdateContainerGroupDefinitionError()
