from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateGameServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateGameServerError:
    def map(self, status_code: int, content: bytes) -> UpdateGameServerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_game_server_error_mapper: Final[ErrorMapper[UpdateGameServerErrorBody]] = _UpdateGameServerError()
