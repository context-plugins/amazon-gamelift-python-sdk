from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterCompute(str, Enum):
    GAME_LIFT_DEREGISTER_COMPUTE = "GameLift.DeregisterCompute"

    __str__ = str.__str__


XAmzTargetDeregisterComputeOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterCompute | str, open_enum_validator(XAmzTargetDeregisterCompute)
]
