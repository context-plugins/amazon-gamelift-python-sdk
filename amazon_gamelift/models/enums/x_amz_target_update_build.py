from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBuild(str, Enum):
    GAME_LIFT_UPDATE_BUILD = "GameLift.UpdateBuild"

    __str__ = str.__str__


XAmzTargetUpdateBuildOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBuild | str, open_enum_validator(XAmzTargetUpdateBuild)
]
