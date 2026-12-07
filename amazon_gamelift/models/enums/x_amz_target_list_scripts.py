from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListScripts(str, Enum):
    GAME_LIFT_LIST_SCRIPTS = "GameLift.ListScripts"

    __str__ = str.__str__


XAmzTargetListScriptsOrStr: TypeAlias = Annotated[
    XAmzTargetListScripts | str, open_enum_validator(XAmzTargetListScripts)
]
