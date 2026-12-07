from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPlayerConnectionDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPlayerConnectionDetailsError:
    def map(self, status_code: int, content: bytes) -> GetPlayerConnectionDetailsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_player_connection_details_error_mapper: Final[
    ErrorMapper[GetPlayerConnectionDetailsErrorBody]
] = _GetPlayerConnectionDetailsError()
