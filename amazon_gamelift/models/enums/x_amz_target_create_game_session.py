from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGameSession(str, Enum):
    GAME_LIFT_CREATE_GAME_SESSION = "GameLift.CreateGameSession"

    __str__ = str.__str__


XAmzTargetCreateGameSessionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGameSession | str, open_enum_validator(XAmzTargetCreateGameSession)
]
