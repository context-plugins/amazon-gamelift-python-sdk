from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateBuildErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateBuildError:
    def map(self, status_code: int, content: bytes) -> UpdateBuildErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_build_error_mapper: Final[ErrorMapper[UpdateBuildErrorBody]] = _UpdateBuildError()
