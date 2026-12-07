from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RequestUploadCredentials2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RequestUploadCredentials2Error:
    def map(self, status_code: int, content: bytes) -> RequestUploadCredentials2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


request_upload_credentials2_error_mapper: Final[
    ErrorMapper[RequestUploadCredentials2ErrorBody]
] = _RequestUploadCredentials2Error()
