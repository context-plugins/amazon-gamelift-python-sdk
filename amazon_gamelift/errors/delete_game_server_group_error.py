from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGameServerGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGameServerGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteGameServerGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_game_server_group_error_mapper: Final[
    ErrorMapper[DeleteGameServerGroupErrorBody]
] = _DeleteGameServerGroupError()
