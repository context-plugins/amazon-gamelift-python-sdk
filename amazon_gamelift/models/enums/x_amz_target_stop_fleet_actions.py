from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopFleetActions(str, Enum):
    GAME_LIFT_STOP_FLEET_ACTIONS = "GameLift.StopFleetActions"

    __str__ = str.__str__


XAmzTargetStopFleetActionsOrStr: TypeAlias = Annotated[
    XAmzTargetStopFleetActions | str, open_enum_validator(XAmzTargetStopFleetActions)
]
