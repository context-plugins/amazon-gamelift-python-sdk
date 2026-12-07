from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResolveAliasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResolveAliasError:
    def map(self, status_code: int, content: bytes) -> ResolveAliasErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


resolve_alias_error_mapper: Final[ErrorMapper[ResolveAliasErrorBody]] = _ResolveAliasError()
