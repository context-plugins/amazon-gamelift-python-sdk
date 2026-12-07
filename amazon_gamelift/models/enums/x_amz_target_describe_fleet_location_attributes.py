from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetLocationAttributes(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_LOCATION_ATTRIBUTES = "GameLift.DescribeFleetLocationAttributes"

    __str__ = str.__str__


XAmzTargetDescribeFleetLocationAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetLocationAttributes | str, open_enum_validator(XAmzTargetDescribeFleetLocationAttributes)
]
