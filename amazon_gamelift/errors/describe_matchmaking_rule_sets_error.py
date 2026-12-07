from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMatchmakingRuleSetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMatchmakingRuleSetsError:
    def map(self, status_code: int, content: bytes) -> DescribeMatchmakingRuleSetsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_matchmaking_rule_sets_error_mapper: Final[
    ErrorMapper[DescribeMatchmakingRuleSetsErrorBody]
] = _DescribeMatchmakingRuleSetsError()
