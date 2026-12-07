from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeVpcPeeringAuthorizationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeVpcPeeringAuthorizationsError:
    def map(self, status_code: int, content: bytes) -> DescribeVpcPeeringAuthorizationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_vpc_peering_authorizations_error_mapper: Final[
    ErrorMapper[DescribeVpcPeeringAuthorizationsErrorBody]
] = _DescribeVpcPeeringAuthorizationsError()
