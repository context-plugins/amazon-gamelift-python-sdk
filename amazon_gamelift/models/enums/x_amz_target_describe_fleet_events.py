from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetEvents(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_EVENTS = "GameLift.DescribeFleetEvents"

    __str__ = str.__str__


XAmzTargetDescribeFleetEventsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetEvents | str, open_enum_validator(XAmzTargetDescribeFleetEvents)
]
