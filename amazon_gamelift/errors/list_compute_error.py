from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListComputeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListComputeError:
    def map(self, status_code: int, content: bytes) -> ListComputeErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_compute_error_mapper: Final[ErrorMapper[ListComputeErrorBody]] = _ListComputeError()
