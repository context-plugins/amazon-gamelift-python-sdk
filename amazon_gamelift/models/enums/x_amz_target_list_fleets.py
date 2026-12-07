from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFleets(str, Enum):
    GAME_LIFT_LIST_FLEETS = "GameLift.ListFleets"

    __str__ = str.__str__


XAmzTargetListFleetsOrStr: TypeAlias = Annotated[XAmzTargetListFleets | str, open_enum_validator(XAmzTargetListFleets)]
