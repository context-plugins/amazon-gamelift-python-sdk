from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartGameSessionPlacement(str, Enum):
    GAME_LIFT_START_GAME_SESSION_PLACEMENT = "GameLift.StartGameSessionPlacement"

    __str__ = str.__str__


XAmzTargetStartGameSessionPlacementOrStr: TypeAlias = Annotated[
    XAmzTargetStartGameSessionPlacement | str, open_enum_validator(XAmzTargetStartGameSessionPlacement)
]
