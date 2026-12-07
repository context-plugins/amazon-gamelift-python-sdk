from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteVpcPeeringAuthorizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteVpcPeeringAuthorizationError:
    def map(self, status_code: int, content: bytes) -> DeleteVpcPeeringAuthorizationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_vpc_peering_authorization_error_mapper: Final[
    ErrorMapper[DeleteVpcPeeringAuthorizationErrorBody]
] = _DeleteVpcPeeringAuthorizationError()
