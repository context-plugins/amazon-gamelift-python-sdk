from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .desired_player_session import DesiredPlayerSession, DesiredPlayerSessionDict
from .game_property import GameProperty, GamePropertyDict
from .player_latency import PlayerLatency, PlayerLatencyDict
from .priority_configuration_override import PriorityConfigurationOverride, PriorityConfigurationOverrideDict


class StartGameSessionPlacementInput(SdkBaseModel):
    placement_id: str = Field(alias="PlacementId")
    """A unique identifier to assign to the new game session placement. This value is developer-defined. The value must
    be unique across all Regions and cannot be reused."""

    game_session_queue_name: str = Field(alias="GameSessionQueueName")
    """Name of the queue to use to place the new game session. You can use either the queue name or ARN value."""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. Avoid using periods (".") in property keys if you plan to search for game sessions by
    properties. Property keys containing periods cannot be searched and will be filtered out from search results due to
    search index limitations. If you use SearchGameSessions API, there is a limit of 500 game property keys across all
    game sessions and all fleets per region. If the limit is exceeded, there will potentially be game session entries
    missing from SearchGameSessions API results"""

    maximum_player_session_count: int = Field(alias="MaximumPlayerSessionCount")
    """The maximum number of players that can be connected simultaneously to the game session."""

    game_session_name: Optional[str] = Field(default=UNSET, alias="GameSessionName")
    """A descriptive label that is associated with a game session. Session names do not need to be unique."""

    player_latencies: Optional[list[PlayerLatency]] = Field(default=UNSET, alias="PlayerLatencies")
    """A set of values, expressed in milliseconds, that indicates the amount of latency that a player experiences when
    connected to a fleet location (Amazon Web Services Regions or custom locations for Amazon GameLift Servers Anywhere
    fleets). This information is used to try to place the new game session where it can offer the best possible gameplay
    experience for the players."""

    desired_player_sessions: Optional[list[DesiredPlayerSession]] = Field(default=UNSET, alias="DesiredPlayerSessions")
    """Set of information on each player to create a player session for."""

    game_session_data: Optional[str] = Field(default=UNSET, alias="GameSessionData")
    """A set of custom game session properties, formatted as a single string value. This data is passed to a game server
    process with a request to start a new game session. For more information, see Start a game session."""

    priority_configuration_override: Optional[PriorityConfigurationOverride] = Field(
        default=UNSET, alias="PriorityConfigurationOverride"
    )


class StartGameSessionPlacementInputDict(TypedDict):
    placement_id: str
    game_session_queue_name: str
    game_properties: NotRequired[list[GamePropertyDict]]
    maximum_player_session_count: int
    game_session_name: NotRequired[str]
    player_latencies: NotRequired[list[PlayerLatencyDict]]
    desired_player_sessions: NotRequired[list[DesiredPlayerSessionDict]]
    game_session_data: NotRequired[str]
    priority_configuration_override: NotRequired[PriorityConfigurationOverrideDict]
