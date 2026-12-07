from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGameSessionQueueErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGameSessionQueueError:
    def map(self, status_code: int, content: bytes) -> DeleteGameSessionQueueErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_game_session_queue_error_mapper: Final[
    ErrorMapper[DeleteGameSessionQueueErrorBody]
] = _DeleteGameSessionQueueError()
