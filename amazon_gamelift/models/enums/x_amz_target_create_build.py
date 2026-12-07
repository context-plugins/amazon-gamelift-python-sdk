from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateBuild(str, Enum):
    GAME_LIFT_CREATE_BUILD = "GameLift.CreateBuild"

    __str__ = str.__str__


XAmzTargetCreateBuildOrStr: TypeAlias = Annotated[
    XAmzTargetCreateBuild | str, open_enum_validator(XAmzTargetCreateBuild)
]
