from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterGameServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterGameServerError:
    def map(self, status_code: int, content: bytes) -> RegisterGameServerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_game_server_error_mapper: Final[ErrorMapper[RegisterGameServerErrorBody]] = _RegisterGameServerError()
