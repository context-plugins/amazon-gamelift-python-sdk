from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAlias(str, Enum):
    GAME_LIFT_DELETE_ALIAS = "GameLift.DeleteAlias"

    __str__ = str.__str__


XAmzTargetDeleteAliasOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAlias | str, open_enum_validator(XAmzTargetDeleteAlias)
]
