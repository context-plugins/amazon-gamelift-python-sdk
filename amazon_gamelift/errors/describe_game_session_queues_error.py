from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGameSessionQueuesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGameSessionQueuesError:
    def map(self, status_code: int, content: bytes) -> DescribeGameSessionQueuesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_game_session_queues_error_mapper: Final[
    ErrorMapper[DescribeGameSessionQueuesErrorBody]
] = _DescribeGameSessionQueuesError()
