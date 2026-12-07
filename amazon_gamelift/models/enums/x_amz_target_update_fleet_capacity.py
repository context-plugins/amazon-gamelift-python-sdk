from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFleetCapacity(str, Enum):
    GAME_LIFT_UPDATE_FLEET_CAPACITY = "GameLift.UpdateFleetCapacity"

    __str__ = str.__str__


XAmzTargetUpdateFleetCapacityOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFleetCapacity | str, open_enum_validator(XAmzTargetUpdateFleetCapacity)
]
