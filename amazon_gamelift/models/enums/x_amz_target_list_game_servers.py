from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGameServers(str, Enum):
    GAME_LIFT_LIST_GAME_SERVERS = "GameLift.ListGameServers"

    __str__ = str.__str__


XAmzTargetListGameServersOrStr: TypeAlias = Annotated[
    XAmzTargetListGameServers | str, open_enum_validator(XAmzTargetListGameServers)
]
