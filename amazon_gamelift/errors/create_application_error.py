from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.gameliftstreams_conflict_exception import GameliftstreamsConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

CreateApplicationErrorBody: TypeAlias = (
    ValidationException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | GameliftstreamsConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateApplicationError:
    def map(self, status_code: int, content: bytes) -> CreateApplicationErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[GameliftstreamsConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


create_application_error_mapper: Final[ErrorMapper[CreateApplicationErrorBody]] = _CreateApplicationError()
