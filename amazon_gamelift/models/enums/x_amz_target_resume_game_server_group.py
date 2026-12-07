from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetResumeGameServerGroup(str, Enum):
    GAME_LIFT_RESUME_GAME_SERVER_GROUP = "GameLift.ResumeGameServerGroup"

    __str__ = str.__str__


XAmzTargetResumeGameServerGroupOrStr: TypeAlias = Annotated[
    XAmzTargetResumeGameServerGroup | str, open_enum_validator(XAmzTargetResumeGameServerGroup)
]
