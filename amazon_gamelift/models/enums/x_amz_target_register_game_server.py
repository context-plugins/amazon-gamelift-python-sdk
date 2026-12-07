from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterGameServer(str, Enum):
    GAME_LIFT_REGISTER_GAME_SERVER = "GameLift.RegisterGameServer"

    __str__ = str.__str__


XAmzTargetRegisterGameServerOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterGameServer | str, open_enum_validator(XAmzTargetRegisterGameServer)
]
