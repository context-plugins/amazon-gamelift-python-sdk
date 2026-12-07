from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterGameServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterGameServerError:
    def map(self, status_code: int, content: bytes) -> DeregisterGameServerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_game_server_error_mapper: Final[ErrorMapper[DeregisterGameServerErrorBody]] = _DeregisterGameServerError()
