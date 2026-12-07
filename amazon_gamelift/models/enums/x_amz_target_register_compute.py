from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterCompute(str, Enum):
    GAME_LIFT_REGISTER_COMPUTE = "GameLift.RegisterCompute"

    __str__ = str.__str__


XAmzTargetRegisterComputeOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterCompute | str, open_enum_validator(XAmzTargetRegisterCompute)
]
