from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGameServerInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGameServerInstancesError:
    def map(self, status_code: int, content: bytes) -> DescribeGameServerInstancesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_game_server_instances_error_mapper: Final[
    ErrorMapper[DescribeGameServerInstancesErrorBody]
] = _DescribeGameServerInstancesError()
