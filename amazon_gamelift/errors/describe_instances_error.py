from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeInstancesError:
    def map(self, status_code: int, content: bytes) -> DescribeInstancesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_instances_error_mapper: Final[ErrorMapper[DescribeInstancesErrorBody]] = _DescribeInstancesError()
