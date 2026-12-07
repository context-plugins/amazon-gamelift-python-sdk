from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetCapacityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetCapacityError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetCapacityErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_capacity_error_mapper: Final[ErrorMapper[DescribeFleetCapacityErrorBody]] = _DescribeFleetCapacityError()
