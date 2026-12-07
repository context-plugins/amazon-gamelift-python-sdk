from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutScalingPolicy(str, Enum):
    GAME_LIFT_PUT_SCALING_POLICY = "GameLift.PutScalingPolicy"

    __str__ = str.__str__


XAmzTargetPutScalingPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutScalingPolicy | str, open_enum_validator(XAmzTargetPutScalingPolicy)
]
