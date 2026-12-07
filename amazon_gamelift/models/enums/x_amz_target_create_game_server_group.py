from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGameServerGroup(str, Enum):
    GAME_LIFT_CREATE_GAME_SERVER_GROUP = "GameLift.CreateGameServerGroup"

    __str__ = str.__str__


XAmzTargetCreateGameServerGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGameServerGroup | str, open_enum_validator(XAmzTargetCreateGameServerGroup)
]
