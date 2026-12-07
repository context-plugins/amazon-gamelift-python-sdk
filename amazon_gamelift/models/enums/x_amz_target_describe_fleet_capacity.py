from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetCapacity(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_CAPACITY = "GameLift.DescribeFleetCapacity"

    __str__ = str.__str__


XAmzTargetDescribeFleetCapacityOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetCapacity | str, open_enum_validator(XAmzTargetDescribeFleetCapacity)
]
