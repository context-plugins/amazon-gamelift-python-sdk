from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameServerInstances(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SERVER_INSTANCES = "GameLift.DescribeGameServerInstances"

    __str__ = str.__str__


XAmzTargetDescribeGameServerInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameServerInstances | str, open_enum_validator(XAmzTargetDescribeGameServerInstances)
]
