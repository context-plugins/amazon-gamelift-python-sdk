from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLocationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLocationsError:
    def map(self, status_code: int, content: bytes) -> ListLocationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_locations_error_mapper: Final[ErrorMapper[ListLocationsErrorBody]] = _ListLocationsError()
