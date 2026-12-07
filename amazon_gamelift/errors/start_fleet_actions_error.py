from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartFleetActionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartFleetActionsError:
    def map(self, status_code: int, content: bytes) -> StartFleetActionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_fleet_actions_error_mapper: Final[ErrorMapper[StartFleetActionsErrorBody]] = _StartFleetActionsError()
