from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContainerFleet(str, Enum):
    GAME_LIFT_UPDATE_CONTAINER_FLEET = "GameLift.UpdateContainerFleet"

    __str__ = str.__str__


XAmzTargetUpdateContainerFleetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContainerFleet | str, open_enum_validator(XAmzTargetUpdateContainerFleet)
]
