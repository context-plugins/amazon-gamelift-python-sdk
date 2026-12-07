from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMatchmaking(str, Enum):
    GAME_LIFT_DESCRIBE_MATCHMAKING = "GameLift.DescribeMatchmaking"

    __str__ = str.__str__


XAmzTargetDescribeMatchmakingOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMatchmaking | str, open_enum_validator(XAmzTargetDescribeMatchmaking)
]
