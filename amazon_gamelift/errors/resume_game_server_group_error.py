from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResumeGameServerGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResumeGameServerGroupError:
    def map(self, status_code: int, content: bytes) -> ResumeGameServerGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


resume_game_server_group_error_mapper: Final[
    ErrorMapper[ResumeGameServerGroupErrorBody]
] = _ResumeGameServerGroupError()
