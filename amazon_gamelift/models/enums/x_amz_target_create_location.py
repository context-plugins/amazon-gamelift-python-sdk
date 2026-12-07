from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLocation(str, Enum):
    GAME_LIFT_CREATE_LOCATION = "GameLift.CreateLocation"

    __str__ = str.__str__


XAmzTargetCreateLocationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateLocation | str, open_enum_validator(XAmzTargetCreateLocation)
]
