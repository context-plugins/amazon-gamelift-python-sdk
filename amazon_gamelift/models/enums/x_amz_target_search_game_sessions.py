from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSearchGameSessions(str, Enum):
    GAME_LIFT_SEARCH_GAME_SESSIONS = "GameLift.SearchGameSessions"

    __str__ = str.__str__


XAmzTargetSearchGameSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetSearchGameSessions | str, open_enum_validator(XAmzTargetSearchGameSessions)
]
