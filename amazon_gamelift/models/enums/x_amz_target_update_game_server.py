from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGameServer(str, Enum):
    GAME_LIFT_UPDATE_GAME_SERVER = "GameLift.UpdateGameServer"

    __str__ = str.__str__


XAmzTargetUpdateGameServerOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGameServer | str, open_enum_validator(XAmzTargetUpdateGameServer)
]
