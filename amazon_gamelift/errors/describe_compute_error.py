from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeComputeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeComputeError:
    def map(self, status_code: int, content: bytes) -> DescribeComputeErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_compute_error_mapper: Final[ErrorMapper[DescribeComputeErrorBody]] = _DescribeComputeError()
