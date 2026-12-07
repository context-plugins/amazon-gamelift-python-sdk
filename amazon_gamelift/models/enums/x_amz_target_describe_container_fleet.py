from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeContainerFleet(str, Enum):
    GAME_LIFT_DESCRIBE_CONTAINER_FLEET = "GameLift.DescribeContainerFleet"

    __str__ = str.__str__


XAmzTargetDescribeContainerFleetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeContainerFleet | str, open_enum_validator(XAmzTargetDescribeContainerFleet)
]
