from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePlayerSessions(str, Enum):
    GAME_LIFT_CREATE_PLAYER_SESSIONS = "GameLift.CreatePlayerSessions"

    __str__ = str.__str__


XAmzTargetCreatePlayerSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePlayerSessions | str, open_enum_validator(XAmzTargetCreatePlayerSessions)
]
