from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteMatchmakingRuleSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteMatchmakingRuleSetError:
    def map(self, status_code: int, content: bytes) -> DeleteMatchmakingRuleSetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_matchmaking_rule_set_error_mapper: Final[
    ErrorMapper[DeleteMatchmakingRuleSetErrorBody]
] = _DeleteMatchmakingRuleSetError()
