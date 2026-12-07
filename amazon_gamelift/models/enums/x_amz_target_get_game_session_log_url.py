from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetGameSessionLogUrl(str, Enum):
    GAME_LIFT_GET_GAME_SESSION_LOG_URL = "GameLift.GetGameSessionLogUrl"

    __str__ = str.__str__


XAmzTargetGetGameSessionLogUrlOrStr: TypeAlias = Annotated[
    XAmzTargetGetGameSessionLogUrl | str, open_enum_validator(XAmzTargetGetGameSessionLogUrl)
]
