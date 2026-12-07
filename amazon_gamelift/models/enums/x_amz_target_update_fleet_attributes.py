from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFleetAttributes(str, Enum):
    GAME_LIFT_UPDATE_FLEET_ATTRIBUTES = "GameLift.UpdateFleetAttributes"

    __str__ = str.__str__


XAmzTargetUpdateFleetAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFleetAttributes | str, open_enum_validator(XAmzTargetUpdateFleetAttributes)
]
