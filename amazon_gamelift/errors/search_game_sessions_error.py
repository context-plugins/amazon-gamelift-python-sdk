from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SearchGameSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SearchGameSessionsError:
    def map(self, status_code: int, content: bytes) -> SearchGameSessionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_game_sessions_error_mapper: Final[ErrorMapper[SearchGameSessionsErrorBody]] = _SearchGameSessionsError()
