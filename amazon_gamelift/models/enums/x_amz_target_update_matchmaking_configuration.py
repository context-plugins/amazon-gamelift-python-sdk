from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateMatchmakingConfiguration(str, Enum):
    GAME_LIFT_UPDATE_MATCHMAKING_CONFIGURATION = "GameLift.UpdateMatchmakingConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateMatchmakingConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateMatchmakingConfiguration | str, open_enum_validator(XAmzTargetUpdateMatchmakingConfiguration)
]
