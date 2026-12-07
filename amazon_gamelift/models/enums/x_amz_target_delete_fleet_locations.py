from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFleetLocations(str, Enum):
    GAME_LIFT_DELETE_FLEET_LOCATIONS = "GameLift.DeleteFleetLocations"

    __str__ = str.__str__


XAmzTargetDeleteFleetLocationsOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFleetLocations | str, open_enum_validator(XAmzTargetDeleteFleetLocations)
]
