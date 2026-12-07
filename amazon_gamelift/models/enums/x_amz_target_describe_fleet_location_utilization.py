from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetLocationUtilization(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_LOCATION_UTILIZATION = "GameLift.DescribeFleetLocationUtilization"

    __str__ = str.__str__


XAmzTargetDescribeFleetLocationUtilizationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetLocationUtilization | str, open_enum_validator(XAmzTargetDescribeFleetLocationUtilization)
]
