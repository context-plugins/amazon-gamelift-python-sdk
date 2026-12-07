from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeVpcPeeringConnectionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeVpcPeeringConnectionsError:
    def map(self, status_code: int, content: bytes) -> DescribeVpcPeeringConnectionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_vpc_peering_connections_error_mapper: Final[
    ErrorMapper[DescribeVpcPeeringConnectionsErrorBody]
] = _DescribeVpcPeeringConnectionsError()
