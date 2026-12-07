from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListScriptsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListScriptsError:
    def map(self, status_code: int, content: bytes) -> ListScriptsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_scripts_error_mapper: Final[ErrorMapper[ListScriptsErrorBody]] = _ListScriptsError()
