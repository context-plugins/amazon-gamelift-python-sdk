from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMatchmakingConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMatchmakingConfigurationsError:
    def map(self, status_code: int, content: bytes) -> DescribeMatchmakingConfigurationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_matchmaking_configurations_error_mapper: Final[
    ErrorMapper[DescribeMatchmakingConfigurationsErrorBody]
] = _DescribeMatchmakingConfigurationsError()
