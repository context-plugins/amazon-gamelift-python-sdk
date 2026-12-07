from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateVpcPeeringConnectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateVpcPeeringConnectionError:
    def map(self, status_code: int, content: bytes) -> CreateVpcPeeringConnectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_vpc_peering_connection_error_mapper: Final[
    ErrorMapper[CreateVpcPeeringConnectionErrorBody]
] = _CreateVpcPeeringConnectionError()
