from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetClaimGameServer(str, Enum):
    GAME_LIFT_CLAIM_GAME_SERVER = "GameLift.ClaimGameServer"

    __str__ = str.__str__


XAmzTargetClaimGameServerOrStr: TypeAlias = Annotated[
    XAmzTargetClaimGameServer | str, open_enum_validator(XAmzTargetClaimGameServer)
]
