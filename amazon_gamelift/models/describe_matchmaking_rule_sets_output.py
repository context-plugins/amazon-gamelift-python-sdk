from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matchmaking_rule_set import MatchmakingRuleSet, MatchmakingRuleSetDict


class DescribeMatchmakingRuleSetsOutput(SdkBaseModel):
    rule_sets: list[MatchmakingRuleSet] = Field(alias="RuleSets")
    """A collection of requested matchmaking rule set objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeMatchmakingRuleSetsOutputDict(TypedDict):
    rule_sets: list[MatchmakingRuleSetDict]
    next_token: NotRequired[str]
