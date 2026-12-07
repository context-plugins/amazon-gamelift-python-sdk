from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetEventsError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetEventsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_events_error_mapper: Final[ErrorMapper[DescribeFleetEventsErrorBody]] = _DescribeFleetEventsError()
