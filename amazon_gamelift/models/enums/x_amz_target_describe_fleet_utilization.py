from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetUtilization(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_UTILIZATION = "GameLift.DescribeFleetUtilization"

    __str__ = str.__str__


XAmzTargetDescribeFleetUtilizationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetUtilization | str, open_enum_validator(XAmzTargetDescribeFleetUtilization)
]
