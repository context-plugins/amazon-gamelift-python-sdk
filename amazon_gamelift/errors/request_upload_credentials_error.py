from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RequestUploadCredentialsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RequestUploadCredentialsError:
    def map(self, status_code: int, content: bytes) -> RequestUploadCredentialsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


request_upload_credentials_error_mapper: Final[
    ErrorMapper[RequestUploadCredentialsErrorBody]
] = _RequestUploadCredentialsError()
