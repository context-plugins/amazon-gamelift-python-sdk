from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteFleetLocationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteFleetLocationsError:
    def map(self, status_code: int, content: bytes) -> DeleteFleetLocationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_fleet_locations_error_mapper: Final[ErrorMapper[DeleteFleetLocationsErrorBody]] = _DeleteFleetLocationsError()
