from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBuilds(str, Enum):
    GAME_LIFT_LIST_BUILDS = "GameLift.ListBuilds"

    __str__ = str.__str__


XAmzTargetListBuildsOrStr: TypeAlias = Annotated[XAmzTargetListBuilds | str, open_enum_validator(XAmzTargetListBuilds)]
