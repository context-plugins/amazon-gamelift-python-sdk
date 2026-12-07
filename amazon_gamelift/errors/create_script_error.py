from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateScriptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateScriptError:
    def map(self, status_code: int, content: bytes) -> CreateScriptErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_script_error_mapper: Final[ErrorMapper[CreateScriptErrorBody]] = _CreateScriptError()
