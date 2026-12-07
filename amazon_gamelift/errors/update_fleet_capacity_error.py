from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFleetCapacityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFleetCapacityError:
    def map(self, status_code: int, content: bytes) -> UpdateFleetCapacityErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_fleet_capacity_error_mapper: Final[ErrorMapper[UpdateFleetCapacityErrorBody]] = _UpdateFleetCapacityError()
