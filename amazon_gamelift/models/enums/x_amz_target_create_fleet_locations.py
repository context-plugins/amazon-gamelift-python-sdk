from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFleetLocations(str, Enum):
    GAME_LIFT_CREATE_FLEET_LOCATIONS = "GameLift.CreateFleetLocations"

    __str__ = str.__str__


XAmzTargetCreateFleetLocationsOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFleetLocations | str, open_enum_validator(XAmzTargetCreateFleetLocations)
]
