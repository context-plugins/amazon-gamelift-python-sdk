from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMatchmakingConfigurations(str, Enum):
    GAME_LIFT_DESCRIBE_MATCHMAKING_CONFIGURATIONS = "GameLift.DescribeMatchmakingConfigurations"

    __str__ = str.__str__


XAmzTargetDescribeMatchmakingConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMatchmakingConfigurations | str, open_enum_validator(XAmzTargetDescribeMatchmakingConfigurations)
]
