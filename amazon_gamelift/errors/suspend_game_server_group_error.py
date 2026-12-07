from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SuspendGameServerGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SuspendGameServerGroupError:
    def map(self, status_code: int, content: bytes) -> SuspendGameServerGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


suspend_game_server_group_error_mapper: Final[
    ErrorMapper[SuspendGameServerGroupErrorBody]
] = _SuspendGameServerGroupError()
