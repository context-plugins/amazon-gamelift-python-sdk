from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetInstanceAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetInstanceAccessError:
    def map(self, status_code: int, content: bytes) -> GetInstanceAccessErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_instance_access_error_mapper: Final[ErrorMapper[GetInstanceAccessErrorBody]] = _GetInstanceAccessError()
