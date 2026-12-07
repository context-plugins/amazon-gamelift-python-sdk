from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePlayerSessionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePlayerSessionsError:
    def map(self, status_code: int, content: bytes) -> DescribePlayerSessionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_player_sessions_error_mapper: Final[
    ErrorMapper[DescribePlayerSessionsErrorBody]
] = _DescribePlayerSessionsError()
