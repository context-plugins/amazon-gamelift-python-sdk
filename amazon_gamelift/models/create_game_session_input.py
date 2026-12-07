from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_property import GameProperty, GamePropertyDict


class CreateGameSessionInput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet to create a game session in. You can use either the fleet ID or ARN value. Each
    request must reference either a fleet ID or alias ID, but not both."""

    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """A unique identifier for the alias associated with the fleet to create a game session in. You can use either the
    alias ID or ARN value. Each request must reference either a fleet ID or alias ID, but not both."""

    maximum_player_session_count: int = Field(alias="MaximumPlayerSessionCount")
    """The maximum number of players that can be connected simultaneously to the game session."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a game session. Session names do not need to be unique."""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. For an example, see Create a game session with custom properties. Avoid using periods (".") in
    property keys if you plan to search for game sessions by properties. Property keys containing periods cannot be
    searched and will be filtered out from search results due to search index limitations. If you use SearchGameSessions
    API, there is a limit of 500 game property keys across all game sessions and all fleets per region. If the limit is
    exceeded, there will potentially b"""

    creator_id: Optional[str] = Field(default=UNSET, alias="CreatorId")
    """A unique identifier for a player or entity creating the game session. If you add a resource creation limit policy
    to a fleet, the CreateGameSession operation requires a CreatorId. Amazon GameLift Servers limits the number of game
    session creation requests with the same CreatorId in a specified time period. If your fleet doesn't have a resource
    creation limit policy and you provide a CreatorId in your CreateGameSession requests, Amazon GameLift Servers limits
    requests to one request per CreatorId per second. To not limit CreateGameSession requests with the same CreatorId,
    don't provide a Creato"""

    game_session_id: Optional[str] = Field(default=UNSET, alias="GameSessionId")
    """This parameter is deprecated. Use IdempotencyToken instead. Custom string that uniquely identifies a request for
    a new game session. Maximum token length is 48 characters. If provided, this string is included in the new game
    session's ID."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="IdempotencyToken")
    """Custom string that uniquely identifies the new game session request. This is useful for ensuring that game
    session requests with the same idempotency token are processed only once. Subsequent requests with the same string
    return the original GameSession object, with an updated status. Maximum token length is 48 characters. If provided,
    this string is included in the new game session's ID. The value is always a full ARN in the following format: For
    Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game session -
    arn:aws:gamelift:::gamesession///. Idempotency token"""

    game_session_data: Optional[str] = Field(default=UNSET, alias="GameSessionData")
    """A set of custom game session properties, formatted as a single string value. This data is passed to a game server
    process with a request to start a new game session. For more information, see Start a game session."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """A fleet's remote location to place the new game session in. If this parameter is not set, the new game session is
    placed in the fleet's home Region. Specify a remote location with an Amazon Web Services Region code such as
    us-west-2. When using an Anywhere fleet, this parameter is required and must be set to the Anywhere fleet's custom
    location."""


class CreateGameSessionInputDict(TypedDict):
    fleet_id: NotRequired[str]
    alias_id: NotRequired[str]
    maximum_player_session_count: int
    name: NotRequired[str]
    game_properties: NotRequired[list[GamePropertyDict]]
    creator_id: NotRequired[str]
    game_session_id: NotRequired[str]
    idempotency_token: NotRequired[str]
    game_session_data: NotRequired[str]
    location: NotRequired[str]
