from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTerminateGameSession(str, Enum):
    GAME_LIFT_TERMINATE_GAME_SESSION = "GameLift.TerminateGameSession"

    __str__ = str.__str__


XAmzTargetTerminateGameSessionOrStr: TypeAlias = Annotated[
    XAmzTargetTerminateGameSession | str, open_enum_validator(XAmzTargetTerminateGameSession)
]
