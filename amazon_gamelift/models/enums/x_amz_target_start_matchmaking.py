from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMatchmaking(str, Enum):
    GAME_LIFT_START_MATCHMAKING = "GameLift.StartMatchmaking"

    __str__ = str.__str__


XAmzTargetStartMatchmakingOrStr: TypeAlias = Annotated[
    XAmzTargetStartMatchmaking | str, open_enum_validator(XAmzTargetStartMatchmaking)
]
