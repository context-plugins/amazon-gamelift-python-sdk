from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteScriptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteScriptError:
    def map(self, status_code: int, content: bytes) -> DeleteScriptErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_script_error_mapper: Final[ErrorMapper[DeleteScriptErrorBody]] = _DeleteScriptError()
