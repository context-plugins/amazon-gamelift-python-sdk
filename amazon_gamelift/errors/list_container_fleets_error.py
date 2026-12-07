from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListContainerFleetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListContainerFleetsError:
    def map(self, status_code: int, content: bytes) -> ListContainerFleetsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_container_fleets_error_mapper: Final[ErrorMapper[ListContainerFleetsErrorBody]] = _ListContainerFleetsError()
