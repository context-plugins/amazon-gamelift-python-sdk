from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeScalingPolicies(str, Enum):
    GAME_LIFT_DESCRIBE_SCALING_POLICIES = "GameLift.DescribeScalingPolicies"

    __str__ = str.__str__


XAmzTargetDescribeScalingPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeScalingPolicies | str, open_enum_validator(XAmzTargetDescribeScalingPolicies)
]
