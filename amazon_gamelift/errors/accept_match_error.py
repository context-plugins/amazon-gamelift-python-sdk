from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcceptMatchErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcceptMatchError:
    def map(self, status_code: int, content: bytes) -> AcceptMatchErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


accept_match_error_mapper: Final[ErrorMapper[AcceptMatchErrorBody]] = _AcceptMatchError()
