from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContainerFleets(str, Enum):
    GAME_LIFT_LIST_CONTAINER_FLEETS = "GameLift.ListContainerFleets"

    __str__ = str.__str__


XAmzTargetListContainerFleetsOrStr: TypeAlias = Annotated[
    XAmzTargetListContainerFleets | str, open_enum_validator(XAmzTargetListContainerFleets)
]
