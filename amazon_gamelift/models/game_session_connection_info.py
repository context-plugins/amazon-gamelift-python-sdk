from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.player_gateway_status_game_session_connection_info import PlayerGatewayStatusGameSessionConnectionInfoOrStr
from .matched_player_session import MatchedPlayerSession, MatchedPlayerSessionDict


class GameSessionConnectionInfo(SdkBaseModel):
    game_session_arn: Optional[str] = Field(default=UNSET, alias="GameSessionArn")
    """An identifier for the game session that is unique across all regions. The value is always a full ARN in the
    following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game session
    - arn:aws:gamelift:::gamesession///."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of the game session. To connect to a Amazon GameLift Servers game server, an app needs both the IP
    address and port number."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS identifier assigned to the instance that is running the game session. Values have the following format:
    TLS-enabled fleets: ..amazongamelift.com. Non-TLS-enabled fleets: ec2-.compute.amazonaws.com. (See Amazon EC2
    Instance IP Addressing.) When connecting to a game session that is running on a TLS-enabled fleet, you must use the
    DNS name, not the IP address."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number for the game session. To connect to a Amazon GameLift Servers game server, an app needs both the
    IP address and port number."""

    matched_player_sessions: Optional[list[MatchedPlayerSession]] = Field(default=UNSET, alias="MatchedPlayerSessions")
    """A collection of player session IDs, one for each player ID that was included in the original matchmaking
    request."""

    player_gateway_status: Optional[PlayerGatewayStatusGameSessionConnectionInfoOrStr] = Field(
        default=UNSET, alias="PlayerGatewayStatus"
    )
    """The current status of player gateway for the game session. Note, even if a fleet has PlayerGatewayMode configured
    as ENABLED, player gateway might not be available in a specific location. For more information about locations where
    player gateway is supported, see supported locations. Possible values include: ENABLED -- Player gateway is
    available for this game session. DISABLED -- Player gateway is not available for this game session."""


class GameSessionConnectionInfoDict(TypedDict):
    game_session_arn: NotRequired[str]
    ip_address: NotRequired[str]
    dns_name: NotRequired[str]
    port: NotRequired[int]
    matched_player_sessions: NotRequired[list[MatchedPlayerSessionDict]]
    player_gateway_status: NotRequired[PlayerGatewayStatusGameSessionConnectionInfoOrStr]
