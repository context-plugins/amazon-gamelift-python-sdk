from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetLocationCapacityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetLocationCapacityError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetLocationCapacityErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_location_capacity_error_mapper: Final[
    ErrorMapper[DescribeFleetLocationCapacityErrorBody]
] = _DescribeFleetLocationCapacityError()
