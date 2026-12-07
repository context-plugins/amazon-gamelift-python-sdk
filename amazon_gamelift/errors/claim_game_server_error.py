from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ClaimGameServerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ClaimGameServerError:
    def map(self, status_code: int, content: bytes) -> ClaimGameServerErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


claim_game_server_error_mapper: Final[ErrorMapper[ClaimGameServerErrorBody]] = _ClaimGameServerError()
