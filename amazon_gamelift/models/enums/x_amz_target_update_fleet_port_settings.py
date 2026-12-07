from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFleetPortSettings(str, Enum):
    GAME_LIFT_UPDATE_FLEET_PORT_SETTINGS = "GameLift.UpdateFleetPortSettings"

    __str__ = str.__str__


XAmzTargetUpdateFleetPortSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFleetPortSettings | str, open_enum_validator(XAmzTargetUpdateFleetPortSettings)
]
