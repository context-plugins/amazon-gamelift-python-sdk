from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateAlias(str, Enum):
    GAME_LIFT_CREATE_ALIAS = "GameLift.CreateAlias"

    __str__ = str.__str__


XAmzTargetCreateAliasOrStr: TypeAlias = Annotated[
    XAmzTargetCreateAlias | str, open_enum_validator(XAmzTargetCreateAlias)
]
