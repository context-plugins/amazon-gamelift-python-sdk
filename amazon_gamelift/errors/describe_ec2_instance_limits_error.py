from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEc2InstanceLimitsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEc2InstanceLimitsError:
    def map(self, status_code: int, content: bytes) -> DescribeEc2InstanceLimitsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_ec2_instance_limits_error_mapper: Final[
    ErrorMapper[DescribeEc2InstanceLimitsErrorBody]
] = _DescribeEc2InstanceLimitsError()
