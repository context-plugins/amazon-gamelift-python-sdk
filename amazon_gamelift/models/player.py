from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class Player(SdkBaseModel):
    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player"""

    player_attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="PlayerAttributes")
    """A collection of key:value pairs containing player information for use in matchmaking. Player attribute keys must
    match the playerAttributes used in a matchmaking rule set. Example: "PlayerAttributes": {"skill": {"N": "23"},
    "gameMode": {"S": "deathmatch"}}. You can provide up to 10 PlayerAttributes."""

    team: Optional[str] = Field(default=UNSET, alias="Team")
    """Name of the team that the player is assigned to in a match. Team names are defined in a matchmaking rule set."""

    latency_in_ms: Optional[dict[str, int]] = Field(default=UNSET, alias="LatencyInMs")
    """A set of values, expressed in milliseconds, that indicates the amount of latency that a player experiences when
    connected to a fleet location (Amazon Web Services Regions or custom locations for Amazon GameLift Servers Anywhere
    fleets). If this property is present, FlexMatch considers placing the match only in Regions for which latency is
    reported. If a matchmaker has a rule that evaluates player latency, players must report latency in order to be
    matched. If no latency is reported in this scenario, FlexMatch assumes that no Regions are available to the player
    and the ticket is not matchable."""


class PlayerDict(TypedDict):
    player_id: NotRequired[str]
    player_attributes: NotRequired[dict[str, AttributeValueDict]]
    team: NotRequired[str]
    latency_in_ms: NotRequired[dict[str, int]]
