from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGameSessionQueue(str, Enum):
    GAME_LIFT_CREATE_GAME_SESSION_QUEUE = "GameLift.CreateGameSessionQueue"

    __str__ = str.__str__


XAmzTargetCreateGameSessionQueueOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGameSessionQueue | str, open_enum_validator(XAmzTargetCreateGameSessionQueue)
]
