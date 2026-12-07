from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePlayerSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePlayerSessionsError:
    def map(self, status_code: int, content: bytes) -> CreatePlayerSessionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_player_sessions_error_mapper: Final[ErrorMapper[CreatePlayerSessionsErrorBody]] = _CreatePlayerSessionsError()
