from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteScalingPolicy(str, Enum):
    GAME_LIFT_DELETE_SCALING_POLICY = "GameLift.DeleteScalingPolicy"

    __str__ = str.__str__


XAmzTargetDeleteScalingPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteScalingPolicy | str, open_enum_validator(XAmzTargetDeleteScalingPolicy)
]
