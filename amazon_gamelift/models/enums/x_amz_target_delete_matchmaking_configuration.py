from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteMatchmakingConfiguration(str, Enum):
    GAME_LIFT_DELETE_MATCHMAKING_CONFIGURATION = "GameLift.DeleteMatchmakingConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteMatchmakingConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteMatchmakingConfiguration | str, open_enum_validator(XAmzTargetDeleteMatchmakingConfiguration)
]
