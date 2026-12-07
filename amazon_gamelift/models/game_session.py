from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.player_gateway_status_game_session import PlayerGatewayStatusGameSessionOrStr
from .enums.player_session_creation_policy import PlayerSessionCreationPolicyOrStr
from .enums.status_game_session import StatusGameSessionOrStr
from .enums.status_reason import StatusReasonOrStr
from .game_property import GameProperty, GamePropertyDict


class GameSession(SdkBaseModel):
    game_session_id: Optional[str] = Field(default=UNSET, alias="GameSessionId")
    """An identifier for the game session that is unique across all regions. The value is always a full ARN in the
    following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game session
    - arn:aws:gamelift:::gamesession///."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a game session. Session names do not need to be unique."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that the game session is running on."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) associated with the GameLift fleet that this game session is running on."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    termination_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TerminationTime")
    """A time stamp indicating when this data object was terminated. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    current_player_session_count: Optional[int] = Field(default=UNSET, alias="CurrentPlayerSessionCount")
    """Number of players currently in the game session."""

    maximum_player_session_count: Optional[int] = Field(default=UNSET, alias="MaximumPlayerSessionCount")
    """The maximum number of players that can be connected simultaneously to the game session."""

    status: Optional[StatusGameSessionOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the game session. A game session must have an ACTIVE status to have player sessions."""

    status_reason: Optional[StatusReasonOrStr] = Field(default=UNSET, alias="StatusReason")
    """Provides additional information about game session status. INTERRUPTED -- The game session was hosted on an EC2
    Spot instance that was reclaimed, causing the active game session to be stopped. TRIGGERED_ON_PROCESS_TERMINATE –
    The game session was stopped by calling TerminateGameSession with the termination mode TRIGGER_ON_PROCESS_TERMINATE.
    FORCE_TERMINATED – The game session was stopped by calling TerminateGameSession with the termination mode
    FORCE_TERMINATE."""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. Avoid using periods (".") in property keys if you plan to search for game sessions by
    properties. Property keys containing periods cannot be searched and will be filtered out from search results due to
    search index limitations. If you use SearchGameSessions API, there is a limit of 500 game property keys across all
    game sessions and all fleets per region. If the limit is exceeded, there will potentially be game session entries
    missing from SearchGameSessions API results"""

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

    player_session_creation_policy: Optional[PlayerSessionCreationPolicyOrStr] = Field(
        default=UNSET, alias="PlayerSessionCreationPolicy"
    )
    """Indicates whether the game session is accepting new players."""

    creator_id: Optional[str] = Field(default=UNSET, alias="CreatorId")
    """A unique identifier for a player. This ID is used to enforce a resource protection policy (if one exists), that
    limits the number of game sessions a player can create."""

    game_session_data: Optional[str] = Field(default=UNSET, alias="GameSessionData")
    """A set of custom game session properties, formatted as a single string value. This data is passed to a game server
    process with a request to start a new game session. For more information, see Start a game session."""

    matchmaker_data: Optional[str] = Field(default=UNSET, alias="MatchmakerData")
    """Information about the matchmaking process that resulted in the game session, if matchmaking was used. Data is in
    JSON syntax, formatted as a string. Information includes the matchmaker ID as well as player attributes and team
    assignments. For more details on matchmaker data, see Match Data. Matchmaker data is updated whenever new players
    are added during a successful backfill (see StartMatchBackfill)."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location where the game session is running. This value might specify the fleet's home Region or a
    remote location. Location is expressed as an Amazon Web Services Region code such as us-west-2."""

    compute_name: Optional[str] = Field(default=UNSET, alias="ComputeName")
    """A descriptive label for the compute resource. The compute resource that is hosting the game session. For EC2
    fleets, this is the EC2 instance ID. For Container fleets, each game server container group on a fleet instance is
    assigned a compute name. For Anywhere fleets, this is the custom compute name."""

    player_gateway_status: Optional[PlayerGatewayStatusGameSessionOrStr] = Field(
        default=UNSET, alias="PlayerGatewayStatus"
    )
    """Indicates whether player gateway is available for use for this game session. Note, even if a fleet has
    PlayerGatewayMode configured as ENABLED, player gateway might not be available in a specific location. For more
    information about locations where player gateway is supported, see Amazon GameLift Servers service locations.
    Possible values include: ENABLED -- Player gateway is available for routing player connections for this game
    session. DISABLED -- Player gateway is not available for this game session."""


class GameSessionDict(TypedDict):
    game_session_id: NotRequired[str]
    name: NotRequired[str]
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    termination_time: NotRequired[RFC3339DateTime]
    current_player_session_count: NotRequired[int]
    maximum_player_session_count: NotRequired[int]
    status: NotRequired[StatusGameSessionOrStr]
    status_reason: NotRequired[StatusReasonOrStr]
    game_properties: NotRequired[list[GamePropertyDict]]
    ip_address: NotRequired[str]
    dns_name: NotRequired[str]
    port: NotRequired[int]
    player_session_creation_policy: NotRequired[PlayerSessionCreationPolicyOrStr]
    creator_id: NotRequired[str]
    game_session_data: NotRequired[str]
    matchmaker_data: NotRequired[str]
    location: NotRequired[str]
    compute_name: NotRequired[str]
    player_gateway_status: NotRequired[PlayerGatewayStatusGameSessionOrStr]
