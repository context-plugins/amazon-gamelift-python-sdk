from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEc2InstanceLimits(str, Enum):
    GAME_LIFT_DESCRIBE_EC2_INSTANCE_LIMITS = "GameLift.DescribeEC2InstanceLimits"

    __str__ = str.__str__


XAmzTargetDescribeEc2InstanceLimitsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEc2InstanceLimits | str, open_enum_validator(XAmzTargetDescribeEc2InstanceLimits)
]
