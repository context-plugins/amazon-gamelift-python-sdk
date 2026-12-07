from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFleet(str, Enum):
    GAME_LIFT_DELETE_FLEET = "GameLift.DeleteFleet"

    __str__ = str.__str__


XAmzTargetDeleteFleetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFleet | str, open_enum_validator(XAmzTargetDeleteFleet)
]
