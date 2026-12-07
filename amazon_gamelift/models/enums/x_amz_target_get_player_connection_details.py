from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPlayerConnectionDetails(str, Enum):
    GAME_LIFT_GET_PLAYER_CONNECTION_DETAILS = "GameLift.GetPlayerConnectionDetails"

    __str__ = str.__str__


XAmzTargetGetPlayerConnectionDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetPlayerConnectionDetails | str, open_enum_validator(XAmzTargetGetPlayerConnectionDetails)
]
