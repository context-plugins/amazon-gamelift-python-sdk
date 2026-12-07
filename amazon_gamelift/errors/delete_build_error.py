from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBuildErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBuildError:
    def map(self, status_code: int, content: bytes) -> DeleteBuildErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_build_error_mapper: Final[ErrorMapper[DeleteBuildErrorBody]] = _DeleteBuildError()
