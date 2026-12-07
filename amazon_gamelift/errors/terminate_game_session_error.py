from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TerminateGameSessionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TerminateGameSessionError:
    def map(self, status_code: int, content: bytes) -> TerminateGameSessionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


terminate_game_session_error_mapper: Final[ErrorMapper[TerminateGameSessionErrorBody]] = _TerminateGameSessionError()
