from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGameServerGroup(str, Enum):
    GAME_LIFT_DELETE_GAME_SERVER_GROUP = "GameLift.DeleteGameServerGroup"

    __str__ = str.__str__


XAmzTargetDeleteGameServerGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGameServerGroup | str, open_enum_validator(XAmzTargetDeleteGameServerGroup)
]
