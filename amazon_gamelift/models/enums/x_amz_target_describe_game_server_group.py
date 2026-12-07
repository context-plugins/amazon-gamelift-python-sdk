from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameServerGroup(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SERVER_GROUP = "GameLift.DescribeGameServerGroup"

    __str__ = str.__str__


XAmzTargetDescribeGameServerGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameServerGroup | str, open_enum_validator(XAmzTargetDescribeGameServerGroup)
]
