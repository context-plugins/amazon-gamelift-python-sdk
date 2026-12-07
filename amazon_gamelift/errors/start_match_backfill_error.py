from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMatchBackfillErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMatchBackfillError:
    def map(self, status_code: int, content: bytes) -> StartMatchBackfillErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_match_backfill_error_mapper: Final[ErrorMapper[StartMatchBackfillErrorBody]] = _StartMatchBackfillError()
