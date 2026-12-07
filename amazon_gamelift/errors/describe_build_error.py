from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBuildErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBuildError:
    def map(self, status_code: int, content: bytes) -> DescribeBuildErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_build_error_mapper: Final[ErrorMapper[DescribeBuildErrorBody]] = _DescribeBuildError()
