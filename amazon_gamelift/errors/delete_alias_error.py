from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAliasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAliasError:
    def map(self, status_code: int, content: bytes) -> DeleteAliasErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_alias_error_mapper: Final[ErrorMapper[DeleteAliasErrorBody]] = _DeleteAliasError()
