from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRuntimeConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRuntimeConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateRuntimeConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_runtime_configuration_error_mapper: Final[
    ErrorMapper[UpdateRuntimeConfigurationErrorBody]
] = _UpdateRuntimeConfigurationError()
