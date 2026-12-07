from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGameSessionQueue(str, Enum):
    GAME_LIFT_DELETE_GAME_SESSION_QUEUE = "GameLift.DeleteGameSessionQueue"

    __str__ = str.__str__


XAmzTargetDeleteGameSessionQueueOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGameSessionQueue | str, open_enum_validator(XAmzTargetDeleteGameSessionQueue)
]
