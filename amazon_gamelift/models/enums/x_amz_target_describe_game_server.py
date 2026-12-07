from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameServer(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SERVER = "GameLift.DescribeGameServer"

    __str__ = str.__str__


XAmzTargetDescribeGameServerOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameServer | str, open_enum_validator(XAmzTargetDescribeGameServer)
]
