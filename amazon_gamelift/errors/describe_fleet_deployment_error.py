from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFleetDeploymentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFleetDeploymentError:
    def map(self, status_code: int, content: bytes) -> DescribeFleetDeploymentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_fleet_deployment_error_mapper: Final[
    ErrorMapper[DescribeFleetDeploymentErrorBody]
] = _DescribeFleetDeploymentError()
