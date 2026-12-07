from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePlayerSessions(str, Enum):
    GAME_LIFT_DESCRIBE_PLAYER_SESSIONS = "GameLift.DescribePlayerSessions"

    __str__ = str.__str__


XAmzTargetDescribePlayerSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePlayerSessions | str, open_enum_validator(XAmzTargetDescribePlayerSessions)
]
