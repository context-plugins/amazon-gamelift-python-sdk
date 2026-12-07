from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartFleetActions(str, Enum):
    GAME_LIFT_START_FLEET_ACTIONS = "GameLift.StartFleetActions"

    __str__ = str.__str__


XAmzTargetStartFleetActionsOrStr: TypeAlias = Annotated[
    XAmzTargetStartFleetActions | str, open_enum_validator(XAmzTargetStartFleetActions)
]
