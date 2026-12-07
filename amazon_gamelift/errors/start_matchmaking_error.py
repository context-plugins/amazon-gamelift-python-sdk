from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMatchmakingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMatchmakingError:
    def map(self, status_code: int, content: bytes) -> StartMatchmakingErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_matchmaking_error_mapper: Final[ErrorMapper[StartMatchmakingErrorBody]] = _StartMatchmakingError()
