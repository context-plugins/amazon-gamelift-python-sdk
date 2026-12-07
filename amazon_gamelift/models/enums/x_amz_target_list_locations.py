from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLocations(str, Enum):
    GAME_LIFT_LIST_LOCATIONS = "GameLift.ListLocations"

    __str__ = str.__str__


XAmzTargetListLocationsOrStr: TypeAlias = Annotated[
    XAmzTargetListLocations | str, open_enum_validator(XAmzTargetListLocations)
]
