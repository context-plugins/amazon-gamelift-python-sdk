from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateMatchmakingRuleSet(str, Enum):
    GAME_LIFT_CREATE_MATCHMAKING_RULE_SET = "GameLift.CreateMatchmakingRuleSet"

    __str__ = str.__str__


XAmzTargetCreateMatchmakingRuleSetOrStr: TypeAlias = Annotated[
    XAmzTargetCreateMatchmakingRuleSet | str, open_enum_validator(XAmzTargetCreateMatchmakingRuleSet)
]
