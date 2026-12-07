from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MatchmakingRuleSet(SdkBaseModel):
    rule_set_name: Optional[str] = Field(default=UNSET, alias="RuleSetName")
    """A unique identifier for the matchmaking rule set"""

    rule_set_arn: Optional[str] = Field(default=UNSET, alias="RuleSetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers matchmaking rule set resource and
    uniquely identifies it. ARNs are unique across all Regions. Format is arn:aws:gamelift:::matchmakingruleset/. In a
    GameLift rule set ARN, the resource ID matches the RuleSetName value."""

    rule_set_body: str = Field(alias="RuleSetBody")
    """A collection of matchmaking rules, formatted as a JSON string. Comments are not allowed in JSON, but most
    elements support a description field."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""


class MatchmakingRuleSetDict(TypedDict):
    rule_set_name: NotRequired[str]
    rule_set_arn: NotRequired[str]
    rule_set_body: str
    creation_time: NotRequired[RFC3339DateTime]
