from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInstances(str, Enum):
    GAME_LIFT_DESCRIBE_INSTANCES = "GameLift.DescribeInstances"

    __str__ = str.__str__


XAmzTargetDescribeInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInstances | str, open_enum_validator(XAmzTargetDescribeInstances)
]
