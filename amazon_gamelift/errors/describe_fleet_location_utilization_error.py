from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetLocationUtilizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetLocationUtilizationError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetLocationUtilizationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_location_utilization_error_mapper: Final[
    ErrorMapper[DescribeFleetLocationUtilizationErrorBody]
] = _DescribeFleetLocationUtilizationError()
