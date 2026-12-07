from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetResolveAlias(str, Enum):
    GAME_LIFT_RESOLVE_ALIAS = "GameLift.ResolveAlias"

    __str__ = str.__str__


XAmzTargetResolveAliasOrStr: TypeAlias = Annotated[
    XAmzTargetResolveAlias | str, open_enum_validator(XAmzTargetResolveAlias)
]
