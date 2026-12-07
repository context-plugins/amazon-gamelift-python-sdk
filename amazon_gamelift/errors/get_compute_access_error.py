from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetComputeAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetComputeAccessError:
    def map(self, status_code: int, content: bytes) -> GetComputeAccessErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_compute_access_error_mapper: Final[ErrorMapper[GetComputeAccessErrorBody]] = _GetComputeAccessError()
