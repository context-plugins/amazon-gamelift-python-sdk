from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGameServerGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGameServerGroupsError:
    def map(self, status_code: int, content: bytes) -> ListGameServerGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_game_server_groups_error_mapper: Final[ErrorMapper[ListGameServerGroupsErrorBody]] = _ListGameServerGroupsError()
