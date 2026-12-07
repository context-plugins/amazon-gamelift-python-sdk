from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGameSessionPlacement(str, Enum):
    GAME_LIFT_DESCRIBE_GAME_SESSION_PLACEMENT = "GameLift.DescribeGameSessionPlacement"

    __str__ = str.__str__


XAmzTargetDescribeGameSessionPlacementOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGameSessionPlacement | str, open_enum_validator(XAmzTargetDescribeGameSessionPlacement)
]
