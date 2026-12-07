from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteScript(str, Enum):
    GAME_LIFT_DELETE_SCRIPT = "GameLift.DeleteScript"

    __str__ = str.__str__


XAmzTargetDeleteScriptOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteScript | str, open_enum_validator(XAmzTargetDeleteScript)
]
