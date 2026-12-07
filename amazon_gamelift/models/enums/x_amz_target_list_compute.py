from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCompute(str, Enum):
    GAME_LIFT_LIST_COMPUTE = "GameLift.ListCompute"

    __str__ = str.__str__


XAmzTargetListComputeOrStr: TypeAlias = Annotated[
    XAmzTargetListCompute | str, open_enum_validator(XAmzTargetListCompute)
]
