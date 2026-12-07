from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGameSessionQueue(str, Enum):
    GAME_LIFT_UPDATE_GAME_SESSION_QUEUE = "GameLift.UpdateGameSessionQueue"

    __str__ = str.__str__


XAmzTargetUpdateGameSessionQueueOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGameSessionQueue | str, open_enum_validator(XAmzTargetUpdateGameSessionQueue)
]
