from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLocationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLocationError:
    def map(self, status_code: int, content: bytes) -> DeleteLocationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_location_error_mapper: Final[ErrorMapper[DeleteLocationErrorBody]] = _DeleteLocationError()
