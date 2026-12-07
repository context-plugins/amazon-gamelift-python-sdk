from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetPortSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetPortSettingsError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetPortSettingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_port_settings_error_mapper: Final[
    ErrorMapper[DescribeFleetPortSettingsErrorBody]
] = _DescribeFleetPortSettingsError()
