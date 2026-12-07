from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBuild(str, Enum):
    GAME_LIFT_DESCRIBE_BUILD = "GameLift.DescribeBuild"

    __str__ = str.__str__


XAmzTargetDescribeBuildOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBuild | str, open_enum_validator(XAmzTargetDescribeBuild)
]
