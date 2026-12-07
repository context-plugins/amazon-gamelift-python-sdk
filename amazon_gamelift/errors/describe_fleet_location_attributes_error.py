from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetLocationAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetLocationAttributesError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetLocationAttributesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_location_attributes_error_mapper: Final[
    ErrorMapper[DescribeFleetLocationAttributesErrorBody]
] = _DescribeFleetLocationAttributesError()
