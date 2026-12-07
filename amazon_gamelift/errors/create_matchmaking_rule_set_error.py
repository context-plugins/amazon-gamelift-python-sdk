from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateMatchmakingRuleSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateMatchmakingRuleSetError:
    def map(self, status_code: int, content: bytes) -> CreateMatchmakingRuleSetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_matchmaking_rule_set_error_mapper: Final[
    ErrorMapper[CreateMatchmakingRuleSetErrorBody]
] = _CreateMatchmakingRuleSetError()
