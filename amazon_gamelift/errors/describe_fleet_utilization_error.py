from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetUtilizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetUtilizationError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetUtilizationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_utilization_error_mapper: Final[
    ErrorMapper[DescribeFleetUtilizationErrorBody]
] = _DescribeFleetUtilizationError()
