from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePlayerSession(str, Enum):
    GAME_LIFT_CREATE_PLAYER_SESSION = "GameLift.CreatePlayerSession"

    __str__ = str.__str__


XAmzTargetCreatePlayerSessionOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePlayerSession | str, open_enum_validator(XAmzTargetCreatePlayerSession)
]
