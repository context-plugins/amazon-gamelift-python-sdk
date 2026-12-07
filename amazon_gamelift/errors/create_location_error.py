from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLocationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLocationError:
    def map(self, status_code: int, content: bytes) -> CreateLocationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_location_error_mapper: Final[ErrorMapper[CreateLocationErrorBody]] = _CreateLocationError()
