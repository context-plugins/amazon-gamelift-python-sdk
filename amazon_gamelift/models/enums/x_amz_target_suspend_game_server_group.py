from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSuspendGameServerGroup(str, Enum):
    GAME_LIFT_SUSPEND_GAME_SERVER_GROUP = "GameLift.SuspendGameServerGroup"

    __str__ = str.__str__


XAmzTargetSuspendGameServerGroupOrStr: TypeAlias = Annotated[
    XAmzTargetSuspendGameServerGroup | str, open_enum_validator(XAmzTargetSuspendGameServerGroup)
]
