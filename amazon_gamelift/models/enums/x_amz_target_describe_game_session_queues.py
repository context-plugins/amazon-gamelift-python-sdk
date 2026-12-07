from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameSessionQueues(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SESSION_QUEUES = "GameLift.DescribeGameSessionQueues"

    __str__ = str.__str__


XAmzTargetDescribeGameSessionQueuesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameSessionQueues | str, open_enum_validator(XAmzTargetDescribeGameSessionQueues)
]
