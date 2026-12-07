from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetComputeAccess(str, Enum):
    GAME_LIFT_GET_COMPUTE_ACCESS = "GameLift.GetComputeAccess"

    __str__ = str.__str__


XAmzTargetGetComputeAccessOrStr: TypeAlias = Annotated[
    XAmzTargetGetComputeAccess | str, open_enum_validator(XAmzTargetGetComputeAccess)
]
