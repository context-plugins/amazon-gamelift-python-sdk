from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGameSession(str, Enum):
    GAME_LIFT_UPDATE_GAME_SESSION = "GameLift.UpdateGameSession"

    __str__ = str.__str__


XAmzTargetUpdateGameSessionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGameSession | str, open_enum_validator(XAmzTargetUpdateGameSession)
]
