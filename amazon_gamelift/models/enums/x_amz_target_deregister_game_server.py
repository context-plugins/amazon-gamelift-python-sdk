from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterGameServer(str, Enum):
    GAME_LIFT_DEREGISTER_GAME_SERVER = "GameLift.DeregisterGameServer"

    __str__ = str.__str__


XAmzTargetDeregisterGameServerOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterGameServer | str, open_enum_validator(XAmzTargetDeregisterGameServer)
]
