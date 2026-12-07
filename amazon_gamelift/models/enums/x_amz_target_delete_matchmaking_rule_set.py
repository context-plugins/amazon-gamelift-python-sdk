from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteMatchmakingRuleSet(str, Enum):
    GAME_LIFT_DELETE_MATCHMAKING_RULE_SET = "GameLift.DeleteMatchmakingRuleSet"

    __str__ = str.__str__


XAmzTargetDeleteMatchmakingRuleSetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteMatchmakingRuleSet | str, open_enum_validator(XAmzTargetDeleteMatchmakingRuleSet)
]
