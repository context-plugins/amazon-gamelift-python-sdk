from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopGameSessionPlacement(str, Enum):
    GAME_LIFT_STOP_GAME_SESSION_PLACEMENT = "GameLift.StopGameSessionPlacement"

    __str__ = str.__str__


XAmzTargetStopGameSessionPlacementOrStr: TypeAlias = Annotated[
    XAmzTargetStopGameSessionPlacement | str, open_enum_validator(XAmzTargetStopGameSessionPlacement)
]
