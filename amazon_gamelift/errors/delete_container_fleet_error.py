from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteContainerFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteContainerFleetError:
    def map(self, status_code: int, content: bytes) -> DeleteContainerFleetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_container_fleet_error_mapper: Final[ErrorMapper[DeleteContainerFleetErrorBody]] = _DeleteContainerFleetError()
