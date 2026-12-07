from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMatchmakingRuleSets(str, Enum):
    GAME_LIFT_DESCRIBE_MATCHMAKING_RULE_SETS = "GameLift.DescribeMatchmakingRuleSets"

    __str__ = str.__str__


XAmzTargetDescribeMatchmakingRuleSetsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMatchmakingRuleSets | str, open_enum_validator(XAmzTargetDescribeMatchmakingRuleSets)
]
