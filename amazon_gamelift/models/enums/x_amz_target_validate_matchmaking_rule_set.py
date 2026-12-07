from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetValidateMatchmakingRuleSet(str, Enum):
    GAME_LIFT_VALIDATE_MATCHMAKING_RULE_SET = "GameLift.ValidateMatchmakingRuleSet"

    __str__ = str.__str__


XAmzTargetValidateMatchmakingRuleSetOrStr: TypeAlias = Annotated[
    XAmzTargetValidateMatchmakingRuleSet | str, open_enum_validator(XAmzTargetValidateMatchmakingRuleSet)
]
