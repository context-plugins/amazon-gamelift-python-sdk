from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_matchmaking_ticket import StatusMatchmakingTicketOrStr
from .game_session_connection_info import GameSessionConnectionInfo, GameSessionConnectionInfoDict
from .player import Player, PlayerDict


class MatchmakingTicket(SdkBaseModel):
    ticket_id: Optional[str] = Field(default=UNSET, alias="TicketId")
    """A unique identifier for a matchmaking ticket."""

    configuration_name: Optional[str] = Field(default=UNSET, alias="ConfigurationName")
    """Name of the matchmaking configuration that is used with this ticket. Matchmaking configurations determine how
    players are grouped into a match and how a new game session is created for the match."""

    configuration_arn: Optional[str] = Field(default=UNSET, alias="ConfigurationArn")
    """The Amazon Resource Name (ARN) associated with the GameLift matchmaking configuration resource that is used with
    this ticket."""

    status: Optional[StatusMatchmakingTicketOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the matchmaking request. QUEUED -- The matchmaking request has been received and is currently
    waiting to be processed. SEARCHING -- The matchmaking request is currently being processed. REQUIRES_ACCEPTANCE -- A
    match has been proposed and the players must accept the match. This status is used only with requests that use a
    matchmaking configuration with a player acceptance requirement. PLACING -- The FlexMatch engine has matched players
    and is in the process of placing a new game session for the match. COMPLETED -- Players have been matched and a game
    session is ready to host"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Code to explain the current status. For example, a status reason may indicate when a ticket has returned to
    SEARCHING status after a proposed match fails to receive player acceptances."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Additional information about the current status."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Time stamp indicating when this matchmaking request was received. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Time stamp indicating when the matchmaking request stopped being processed due to successful completion, timeout,
    or cancellation. Format is a number expressed in Unix time as milliseconds (for example "1469498468.057")."""

    players: Optional[list[Player]] = Field(default=UNSET, alias="Players")
    """A set of Player objects, each representing a player to find matches for. Players are identified by a unique
    player ID and may include latency data for use during matchmaking. If the ticket is in status COMPLETED, the Player
    objects include the team the players were assigned to in the resulting match."""

    game_session_connection_info: Optional[GameSessionConnectionInfo] = Field(
        default=UNSET, alias="GameSessionConnectionInfo"
    )
    estimated_wait_time: Optional[int] = Field(default=UNSET, alias="EstimatedWaitTime")
    """Average amount of time (in seconds) that players are currently waiting for a match. If there is not enough recent
    data, this property may be empty."""


class MatchmakingTicketDict(TypedDict):
    ticket_id: NotRequired[str]
    configuration_name: NotRequired[str]
    configuration_arn: NotRequired[str]
    status: NotRequired[StatusMatchmakingTicketOrStr]
    status_reason: NotRequired[str]
    status_message: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    players: NotRequired[list[PlayerDict]]
    game_session_connection_info: NotRequired[GameSessionConnectionInfoDict]
    estimated_wait_time: NotRequired[int]
