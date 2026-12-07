from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthCheck(str, Enum):
    """Indicates health status of the game server. A request that includes this parameter updates the game server's
    LastHealthCheckTime timestamp."""

    HEALTHY = "HEALTHY"

    __str__ = str.__str__


HealthCheckOrStr: TypeAlias = Annotated[HealthCheck | str, open_enum_validator(HealthCheck)]
