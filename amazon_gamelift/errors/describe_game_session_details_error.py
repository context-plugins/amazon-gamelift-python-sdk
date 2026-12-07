from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGameSessionDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGameSessionDetailsError:
    def map(self, status_code: int, content: bytes) -> DescribeGameSessionDetailsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_game_session_details_error_mapper: Final[
    ErrorMapper[DescribeGameSessionDetailsErrorBody]
] = _DescribeGameSessionDetailsError()
