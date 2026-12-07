from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetLocationCapacity(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_LOCATION_CAPACITY = "GameLift.DescribeFleetLocationCapacity"

    __str__ = str.__str__


XAmzTargetDescribeFleetLocationCapacityOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetLocationCapacity | str, open_enum_validator(XAmzTargetDescribeFleetLocationCapacity)
]
