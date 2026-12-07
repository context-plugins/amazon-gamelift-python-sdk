from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateMatchmakingConfiguration(str, Enum):
    GAME_LIFT_CREATE_MATCHMAKING_CONFIGURATION = "GameLift.CreateMatchmakingConfiguration"

    __str__ = str.__str__


XAmzTargetCreateMatchmakingConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateMatchmakingConfiguration | str, open_enum_validator(XAmzTargetCreateMatchmakingConfiguration)
]
