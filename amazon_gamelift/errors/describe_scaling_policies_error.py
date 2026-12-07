from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeScalingPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeScalingPoliciesError:
    def map(self, status_code: int, content: bytes) -> DescribeScalingPoliciesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_scaling_policies_error_mapper: Final[
    ErrorMapper[DescribeScalingPoliciesErrorBody]
] = _DescribeScalingPoliciesError()
