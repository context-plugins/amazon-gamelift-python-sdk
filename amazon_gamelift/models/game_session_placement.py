from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.player_gateway_status_game_session_placement import PlayerGatewayStatusGameSessionPlacementOrStr
from .enums.status_game_session_placement import StatusGameSessionPlacementOrStr
from .game_property import GameProperty, GamePropertyDict
from .placed_player_session import PlacedPlayerSession, PlacedPlayerSessionDict
from .player_latency import PlayerLatency, PlayerLatencyDict
from .priority_configuration_override import PriorityConfigurationOverride, PriorityConfigurationOverrideDict


class GameSessionPlacement(SdkBaseModel):
    placement_id: Optional[str] = Field(default=UNSET, alias="PlacementId")
    """A unique identifier for a game session placement."""

    game_session_queue_name: Optional[str] = Field(default=UNSET, alias="GameSessionQueueName")
    """A descriptive label that is associated with game session queue. Queue names must be unique within each Region."""

    status: Optional[StatusGameSessionPlacementOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the game session placement request. PENDING -- The placement request is in the queue waiting to
    be processed. Game session properties are not yet final. FULFILLED -- A new game session has been successfully
    placed. Game session properties are now final. CANCELLED -- The placement request was canceled. TIMED_OUT -- A new
    game session was not successfully created before the time limit expired. You can resubmit the placement request as
    needed. FAILED -- Amazon GameLift Servers is not able to complete the process of placing the game session. Common
    reasons are the game session te"""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. Avoid using periods (".") in property keys if you plan to search for game sessions by
    properties. Property keys containing periods cannot be searched and will be filtered out from search results due to
    search index limitations. If you use SearchGameSessions API, there is a limit of 500 game property keys across all
    game sessions and all fleets per region. If the limit is exceeded, there will potentially be game session entries
    missing from SearchGameSessions API results"""

    maximum_player_session_count: Optional[int] = Field(default=UNSET, alias="MaximumPlayerSessionCount")
    """The maximum number of players that can be connected simultaneously to the game session."""

    game_session_name: Optional[str] = Field(default=UNSET, alias="GameSessionName")
    """A descriptive label that is associated with a game session. Session names do not need to be unique."""

    game_session_id: Optional[str] = Field(default=UNSET, alias="GameSessionId")
    """An identifier for the game session that is unique across all regions. The value is always a full ARN in the
    following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game session
    - arn:aws:gamelift:::gamesession///. This value is the same as GameSessionArn. This value isn't final until
    placement status is FULFILLED."""

    game_session_arn: Optional[str] = Field(default=UNSET, alias="GameSessionArn")
    """An identifier for the game session that is unique across all regions. The value is always a full ARN in the
    following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game session
    - arn:aws:gamelift:::gamesession///. This value is the same as GameSessionId. This value isn't final until placement
    status is FULFILLED."""

    game_session_region: Optional[str] = Field(default=UNSET, alias="GameSessionRegion")
    """Name of the Region where the game session created by this placement request is running. This value isn't final
    until placement status is FULFILLED."""

    player_latencies: Optional[list[PlayerLatency]] = Field(default=UNSET, alias="PlayerLatencies")
    """A set of values, expressed in milliseconds, that indicates the amount of latency that a player experiences when
    connected to a fleet location (Amazon Web Services Regions or custom locations for Amazon GameLift Servers Anywhere
    fleets)."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Time stamp indicating when this request was placed in the queue. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Time stamp indicating when this request was completed, canceled, or timed out."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of the game session. To connect to a Amazon GameLift Servers game server, an app needs both the IP
    address and port number. This value isn't final until placement status is FULFILLED."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS identifier assigned to the instance that is running the game session. Values have the following format:
    TLS-enabled fleets: ..amazongamelift.com. Non-TLS-enabled fleets: ec2-.compute.amazonaws.com. (See Amazon EC2
    Instance IP Addressing.) When connecting to a game session that is running on a TLS-enabled fleet, you must use the
    DNS name, not the IP address."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number for the game session. To connect to a Amazon GameLift Servers game server, an app needs both the
    IP address and port number. This value isn't final until placement status is FULFILLED."""

    placed_player_sessions: Optional[list[PlacedPlayerSession]] = Field(default=UNSET, alias="PlacedPlayerSessions")
    """A collection of information on player sessions created in response to the game session placement request. These
    player sessions are created only after a new game session is successfully placed (placement status is FULFILLED).
    This information includes the player ID, provided in the placement request, and a corresponding player session
    ID."""

    game_session_data: Optional[str] = Field(default=UNSET, alias="GameSessionData")
    """A set of custom game session properties, formatted as a single string value. This data is passed to a game server
    process with a request to start a new game session. For more information, see Start a game session."""

    matchmaker_data: Optional[str] = Field(default=UNSET, alias="MatchmakerData")
    """Information on the matchmaking process for this game. Data is in JSON syntax, formatted as a string. It
    identifies the matchmaking configuration used to create the match, and contains data on all players assigned to the
    match, including player attributes and team assignments. For more details on matchmaker data, see Match Data."""

    priority_configuration_override: Optional[PriorityConfigurationOverride] = Field(
        default=UNSET, alias="PriorityConfigurationOverride"
    )
    player_gateway_status: Optional[PlayerGatewayStatusGameSessionPlacementOrStr] = Field(
        default=UNSET, alias="PlayerGatewayStatus"
    )
    """The current status of player gateway for the game session placement. Note, even if a fleet has PlayerGatewayMode
    configured as ENABLED, player gateway might not be available in a specific location. For more information about
    locations where player gateway is supported, see Amazon GameLift Servers service locations. Possible values include:
    ENABLED -- Player gateway is available for this game session placement. DISABLED -- Player gateway is not available
    for this game session placement."""


class GameSessionPlacementDict(TypedDict):
    placement_id: NotRequired[str]
    game_session_queue_name: NotRequired[str]
    status: NotRequired[StatusGameSessionPlacementOrStr]
    game_properties: NotRequired[list[GamePropertyDict]]
    maximum_player_session_count: NotRequired[int]
    game_session_name: NotRequired[str]
    game_session_id: NotRequired[str]
    game_session_arn: NotRequired[str]
    game_session_region: NotRequired[str]
    player_latencies: NotRequired[list[PlayerLatencyDict]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    ip_address: NotRequired[str]
    dns_name: NotRequired[str]
    port: NotRequired[int]
    placed_player_sessions: NotRequired[list[PlacedPlayerSessionDict]]
    game_session_data: NotRequired[str]
    matchmaker_data: NotRequired[str]
    priority_configuration_override: NotRequired[PriorityConfigurationOverrideDict]
    player_gateway_status: NotRequired[PlayerGatewayStatusGameSessionPlacementOrStr]
