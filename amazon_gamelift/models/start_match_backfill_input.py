from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .player import Player, PlayerDict


class StartMatchBackfillInput(SdkBaseModel):
    ticket_id: Optional[str] = Field(default=UNSET, alias="TicketId")
    """A unique identifier for a matchmaking ticket. If no ticket ID is specified here, Amazon GameLift Servers will
    generate one in the form of a UUID. Use this identifier to track the match backfill ticket status and retrieve match
    results."""

    configuration_name: str = Field(alias="ConfigurationName")
    """Name of the matchmaker to use for this request. You can use either the configuration name or ARN value. The ARN
    of the matchmaker that was used with the original game session is listed in the GameSession object, MatchmakerData
    property."""

    game_session_arn: Optional[str] = Field(default=UNSET, alias="GameSessionArn")
    """An identifier for the game session that is unique across all regions. The value is always a full ARN in the
    following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game session
    - arn:aws:gamelift:::gamesession///. When using FlexMatch as a standalone matchmaking solution, this parameter is
    not needed."""

    players: list[Player] = Field(alias="Players")
    """Match information on all players that are currently assigned to the game session. This information is used by the
    matchmaker to find new players and add them to the existing game. You can include up to 199 Players in a
    StartMatchBackfill request. PlayerID, PlayerAttributes, Team -- This information is maintained in the GameSession
    object, MatchmakerData property, for all players who are currently assigned to the game session. The matchmaker data
    is in JSON syntax, formatted as a string. For more details, see Match Data. The backfill request must specify the
    team membership for every player. Do"""


class StartMatchBackfillInputDict(TypedDict):
    ticket_id: NotRequired[str]
    configuration_name: str
    game_session_arn: NotRequired[str]
    players: list[PlayerDict]
