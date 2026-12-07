from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ValidateMatchmakingRuleSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ValidateMatchmakingRuleSetError:
    def map(self, status_code: int, content: bytes) -> ValidateMatchmakingRuleSetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


validate_matchmaking_rule_set_error_mapper: Final[
    ErrorMapper[ValidateMatchmakingRuleSetErrorBody]
] = _ValidateMatchmakingRuleSetError()
