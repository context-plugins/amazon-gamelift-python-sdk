from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAlias(str, Enum):
    GAME_LIFT_UPDATE_ALIAS = "GameLift.UpdateAlias"

    __str__ = str.__str__


XAmzTargetUpdateAliasOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAlias | str, open_enum_validator(XAmzTargetUpdateAlias)
]
