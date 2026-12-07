from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAliasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAliasError:
    def map(self, status_code: int, content: bytes) -> DescribeAliasErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_alias_error_mapper: Final[ErrorMapper[DescribeAliasErrorBody]] = _DescribeAliasError()
