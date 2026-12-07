from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateScript(str, Enum):
    GAME_LIFT_CREATE_SCRIPT = "GameLift.CreateScript"

    __str__ = str.__str__


XAmzTargetCreateScriptOrStr: TypeAlias = Annotated[
    XAmzTargetCreateScript | str, open_enum_validator(XAmzTargetCreateScript)
]
