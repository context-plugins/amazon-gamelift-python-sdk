from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetAttributes(str, Enum):
    GAME_LIFT_DESCRIBE_FLEET_ATTRIBUTES = "GameLift.DescribeFleetAttributes"

    __str__ = str.__str__


XAmzTargetDescribeFleetAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetAttributes | str, open_enum_validator(XAmzTargetDescribeFleetAttributes)
]
