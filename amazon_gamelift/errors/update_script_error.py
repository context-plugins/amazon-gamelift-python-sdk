from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateScriptErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateScriptError:
    def map(self, status_code: int, content: bytes) -> UpdateScriptErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_script_error_mapper: Final[ErrorMapper[UpdateScriptErrorBody]] = _UpdateScriptError()
