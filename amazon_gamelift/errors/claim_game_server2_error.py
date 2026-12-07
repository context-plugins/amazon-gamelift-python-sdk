from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ClaimGameServer2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ClaimGameServer2Error:
    def map(self, status_code: int, content: bytes) -> ClaimGameServer2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


claim_game_server2_error_mapper: Final[ErrorMapper[ClaimGameServer2ErrorBody]] = _ClaimGameServer2Error()
