from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCompute(str, Enum):
    GAME_LIFT_DESCRIBE_COMPUTE = "GameLift.DescribeCompute"

    __str__ = str.__str__


XAmzTargetDescribeComputeOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCompute | str, open_enum_validator(XAmzTargetDescribeCompute)
]
