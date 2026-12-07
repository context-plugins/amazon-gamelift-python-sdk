from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameSessions(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SESSIONS = "GameLift.DescribeGameSessions"

    __str__ = str.__str__


XAmzTargetDescribeGameSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameSessions | str, open_enum_validator(XAmzTargetDescribeGameSessions)
]
