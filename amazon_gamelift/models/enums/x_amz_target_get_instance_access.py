from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInstanceAccess(str, Enum):
    GAME_LIFT_GET_INSTANCE_ACCESS = "GameLift.GetInstanceAccess"

    __str__ = str.__str__


XAmzTargetGetInstanceAccessOrStr: TypeAlias = Annotated[
    XAmzTargetGetInstanceAccess | str, open_enum_validator(XAmzTargetGetInstanceAccess)
]
