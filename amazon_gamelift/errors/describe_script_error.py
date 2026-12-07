from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeScriptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeScriptError:
    def map(self, status_code: int, content: bytes) -> DescribeScriptErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_script_error_mapper: Final[ErrorMapper[DescribeScriptErrorBody]] = _DescribeScriptError()
