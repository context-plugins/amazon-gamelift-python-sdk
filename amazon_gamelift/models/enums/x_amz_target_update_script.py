from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateScript(str, Enum):
    GAME_LIFT_UPDATE_SCRIPT = "GameLift.UpdateScript"

    __str__ = str.__str__


XAmzTargetUpdateScriptOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateScript | str, open_enum_validator(XAmzTargetUpdateScript)
]
