from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player import Player, PlayerDict


class StartMatchmakingInput(SdkBaseModel):
    ticket_id: Optional[str] = Field(default=UNSET, alias="TicketId")
    """A unique identifier for a matchmaking ticket. If no ticket ID is specified here, Amazon GameLift Servers will
    generate one in the form of a UUID. Use this identifier to track the matchmaking ticket status and retrieve match
    results."""

    configuration_name: str = Field(alias="ConfigurationName")
    """Name of the matchmaking configuration to use for this request. Matchmaking configurations must exist in the same
    Region as this request. You can use either the configuration name or ARN value."""

    players: list[Player] = Field(alias="Players")
    """Information on each player to be matched. This information must include a player ID, and may contain player
    attributes and latency data to be used in the matchmaking process. After a successful match, Player objects contain
    the name of the team the player is assigned to. You can include up to 10 Players in a StartMatchmaking request."""


class StartMatchmakingInputDict(TypedDict):
    ticket_id: NotRequired[str]
    configuration_name: str
    players: list[PlayerDict]
