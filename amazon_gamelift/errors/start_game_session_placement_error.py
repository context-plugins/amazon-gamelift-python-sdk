from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartGameSessionPlacementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartGameSessionPlacementError:
    def map(self, status_code: int, content: bytes) -> StartGameSessionPlacementErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_game_session_placement_error_mapper: Final[
    ErrorMapper[StartGameSessionPlacementErrorBody]
] = _StartGameSessionPlacementError()
