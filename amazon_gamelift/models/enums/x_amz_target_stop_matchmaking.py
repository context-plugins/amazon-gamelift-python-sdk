from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopMatchmaking(str, Enum):
    GAME_LIFT_STOP_MATCHMAKING = "GameLift.StopMatchmaking"

    __str__ = str.__str__


XAmzTargetStopMatchmakingOrStr: TypeAlias = Annotated[
    XAmzTargetStopMatchmaking | str, open_enum_validator(XAmzTargetStopMatchmaking)
]
