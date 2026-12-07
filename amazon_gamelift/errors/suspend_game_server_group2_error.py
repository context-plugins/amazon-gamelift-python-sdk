from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SuspendGameServerGroup2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SuspendGameServerGroup2Error:
    def map(self, status_code: int, content: bytes) -> SuspendGameServerGroup2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


suspend_game_server_group2_error_mapper: Final[
    ErrorMapper[SuspendGameServerGroup2ErrorBody]
] = _SuspendGameServerGroup2Error()
