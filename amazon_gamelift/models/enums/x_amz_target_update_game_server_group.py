from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGameServerGroup(str, Enum):
    GAME_LIFT_UPDATE_GAME_SERVER_GROUP = "GameLift.UpdateGameServerGroup"

    __str__ = str.__str__


XAmzTargetUpdateGameServerGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGameServerGroup | str, open_enum_validator(XAmzTargetUpdateGameServerGroup)
]
