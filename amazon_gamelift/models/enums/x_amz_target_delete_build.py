from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBuild(str, Enum):
    GAME_LIFT_DELETE_BUILD = "GameLift.DeleteBuild"

    __str__ = str.__str__


XAmzTargetDeleteBuildOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBuild | str, open_enum_validator(XAmzTargetDeleteBuild)
]
