from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteMatchmakingConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteMatchmakingConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteMatchmakingConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_matchmaking_configuration_error_mapper: Final[
    ErrorMapper[DeleteMatchmakingConfigurationErrorBody]
] = _DeleteMatchmakingConfigurationError()
