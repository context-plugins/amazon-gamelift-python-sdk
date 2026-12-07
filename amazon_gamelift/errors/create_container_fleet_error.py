from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateContainerFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateContainerFleetError:
    def map(self, status_code: int, content: bytes) -> CreateContainerFleetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_container_fleet_error_mapper: Final[ErrorMapper[CreateContainerFleetErrorBody]] = _CreateContainerFleetError()
