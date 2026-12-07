from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFleet(str, Enum):
    GAME_LIFT_CREATE_FLEET = "GameLift.CreateFleet"

    __str__ = str.__str__


XAmzTargetCreateFleetOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFleet | str, open_enum_validator(XAmzTargetCreateFleet)
]
