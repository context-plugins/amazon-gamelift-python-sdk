from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_player_session import StatusPlayerSessionOrStr


class PlayerSession(SdkBaseModel):
    player_session_id: Optional[str] = Field(default=UNSET, alias="PlayerSessionId")
    """A unique identifier for a player session."""

    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player that is associated with this player session."""

    game_session_id: Optional[str] = Field(default=UNSET, alias="GameSessionId")
    """An identifier for the game session that is unique across all regions that the player session is connected to. The
    value is always a full ARN in the following format: For Home Region game session - arn:aws:gamelift:::gamesession//.
    For Remote Location game session - arn:aws:gamelift:::gamesession///."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that the player's game session is running on."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) associated with the GameLift fleet that the player's game session is running
    on."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    termination_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TerminationTime")
    """A time stamp indicating when this data object was terminated. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    status: Optional[StatusPlayerSessionOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the player session. Possible player session statuses include the following: RESERVED -- The
    player session request has been received, but the player has not yet connected to the server process and/or been
    validated. ACTIVE -- The player has been validated by the server process and is currently connected. COMPLETED --
    The player connection has been dropped. TIMEDOUT -- A player session request was received, but the player did not
    connect and/or was not validated within the timeout limit (60 seconds)."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of the game session. To connect to a Amazon GameLift Servers game server, an app needs both the IP
    address and port number."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS identifier assigned to the instance that is running the game session. Values have the following format:
    TLS-enabled fleets: ..amazongamelift.com. Non-TLS-enabled fleets: ec2-.compute.amazonaws.com. (See Amazon EC2
    Instance IP Addressing.) When connecting to a game session that is running on a TLS-enabled fleet, you must use the
    DNS name, not the IP address."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Port number for the game session. To connect to a Amazon GameLift Servers server process, an app needs both the
    IP address and port number."""

    player_data: Optional[str] = Field(default=UNSET, alias="PlayerData")
    """Developer-defined information related to a player. Amazon GameLift Servers does not use this data, so it can be
    formatted as needed for use in the game."""


class PlayerSessionDict(TypedDict):
    player_session_id: NotRequired[str]
    player_id: NotRequired[str]
    game_session_id: NotRequired[str]
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    termination_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusPlayerSessionOrStr]
    ip_address: NotRequired[str]
    dns_name: NotRequired[str]
    port: NotRequired[int]
    player_data: NotRequired[str]
