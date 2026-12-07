from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetGameSessionLogUrlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetGameSessionLogUrlError:
    def map(self, status_code: int, content: bytes) -> GetGameSessionLogUrlErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_game_session_log_url_error_mapper: Final[ErrorMapper[GetGameSessionLogUrlErrorBody]] = _GetGameSessionLogUrlError()
