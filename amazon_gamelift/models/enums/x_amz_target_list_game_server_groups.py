from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGameServerGroups(str, Enum):
    GAME_LIFT_LIST_GAME_SERVER_GROUPS = "GameLift.ListGameServerGroups"

    __str__ = str.__str__


XAmzTargetListGameServerGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListGameServerGroups | str, open_enum_validator(XAmzTargetListGameServerGroups)
]
