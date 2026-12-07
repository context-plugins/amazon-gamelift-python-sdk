from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResolveAlias2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResolveAlias2Error:
    def map(self, status_code: int, content: bytes) -> ResolveAlias2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


resolve_alias2_error_mapper: Final[ErrorMapper[ResolveAlias2ErrorBody]] = _ResolveAlias2Error()
