from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .matchmaking_rule_set import MatchmakingRuleSet, MatchmakingRuleSetDict


class CreateMatchmakingRuleSetOutput(SdkBaseModel):
    rule_set: MatchmakingRuleSet = Field(alias="RuleSet")


class CreateMatchmakingRuleSetOutputDict(TypedDict):
    rule_set: MatchmakingRuleSetDict
