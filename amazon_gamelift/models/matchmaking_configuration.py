from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.backfill_mode_matchmaking_configuration import BackfillModeMatchmakingConfigurationOrStr
from .enums.flex_match_mode import FlexMatchModeOrStr
from .game_property import GameProperty, GamePropertyDict


class MatchmakingConfiguration(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A unique identifier for the matchmaking configuration. This name is used to identify the configuration associated
    with a matchmaking request or ticket."""

    configuration_arn: Optional[str] = Field(default=UNSET, alias="ConfigurationArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers matchmaking configuration resource
    and uniquely identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::matchmakingconfiguration/. In a Amazon GameLift Servers configuration ARN, the resource ID
    matches the Name value."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A descriptive label that is associated with matchmaking configuration."""

    game_session_queue_arns: Optional[list[str]] = Field(default=UNSET, alias="GameSessionQueueArns")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers game session queue resource and
    uniquely identifies it. ARNs are unique across all Regions. Format is arn:aws:gamelift:::gamesessionqueue/. Queues
    can be located in any Region. Queues are used to start new Amazon GameLift Servers-hosted game sessions for matches
    that are created with this matchmaking configuration. This property is not set when FlexMatchMode is set to
    STANDALONE."""

    request_timeout_seconds: Optional[int] = Field(default=UNSET, alias="RequestTimeoutSeconds")
    """The maximum duration, in seconds, that a matchmaking ticket can remain in process before timing out. Requests
    that fail due to timing out can be resubmitted as needed."""

    acceptance_timeout_seconds: Optional[int] = Field(default=UNSET, alias="AcceptanceTimeoutSeconds")
    """The length of time (in seconds) to wait for players to accept a proposed match, if acceptance is required. If any
    player rejects the match or fails to accept before the timeout, the ticket continues to look for an acceptable
    match."""

    acceptance_required: Optional[bool] = Field(default=UNSET, alias="AcceptanceRequired")
    """A flag that indicates whether a match that was created with this configuration must be accepted by the matched
    players. To require acceptance, set to TRUE. When this option is enabled, matchmaking tickets use the status
    REQUIRES_ACCEPTANCE to indicate when a completed potential match is waiting for player acceptance."""

    rule_set_name: Optional[str] = Field(default=UNSET, alias="RuleSetName")
    """A unique identifier for the matchmaking rule set to use with this configuration. A matchmaking configuration can
    only use rule sets that are defined in the same Region."""

    rule_set_arn: Optional[str] = Field(default=UNSET, alias="RuleSetArn")
    """The Amazon Resource Name (ARN) associated with the GameLift matchmaking rule set resource that this configuration
    uses."""

    notification_target: Optional[str] = Field(default=UNSET, alias="NotificationTarget")
    """An SNS topic ARN that is set up to receive matchmaking notifications."""

    additional_player_count: Optional[int] = Field(default=UNSET, alias="AdditionalPlayerCount")
    """The number of player slots in a match to keep open for future players. For example, if the configuration's rule
    set specifies a match for a single 12-person team, and the additional player count is set to 2, only 10 players are
    selected for the match. This parameter is not used when FlexMatchMode is set to STANDALONE."""

    custom_event_data: Optional[str] = Field(default=UNSET, alias="CustomEventData")
    """Information to attach to all events related to the matchmaking configuration."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. This information is added to the new GameSession object that is created for a successful match.
    This parameter is not used when FlexMatchMode is set to STANDALONE. Avoid using periods (".") in property keys if
    you plan to search for game sessions by properties. Property keys containing periods cannot be searched and will be
    filtered out from search results due to search index limitations. If you use SearchGameSessions API, there is a
    limit of 500 game property keys acro"""

    game_session_data: Optional[str] = Field(default=UNSET, alias="GameSessionData")
    """A set of custom game session properties, formatted as a single string value. This data is passed to a game server
    process with a request to start a new game session. For more information, see Start a game session. This information
    is added to the new GameSession object that is created for a successful match. This parameter is not used when
    FlexMatchMode is set to STANDALONE."""

    backfill_mode: Optional[BackfillModeMatchmakingConfigurationOrStr] = Field(default=UNSET, alias="BackfillMode")
    """The method used to backfill game sessions created with this matchmaking configuration. MANUAL indicates that the
    game makes backfill requests or does not use the match backfill feature. AUTOMATIC indicates that GameLift creates
    backfill requests whenever a game session has one or more open slots. Learn more about manual and automatic backfill
    in Backfill existing games with FlexMatch. Automatic backfill is not available when FlexMatchMode is set to
    STANDALONE."""

    flex_match_mode: Optional[FlexMatchModeOrStr] = Field(default=UNSET, alias="FlexMatchMode")
    """Indicates whether this matchmaking configuration is being used with Amazon GameLift Servers hosting or as a
    standalone matchmaking solution. STANDALONE - FlexMatch forms matches and returns match information, including
    players and team assignments, in a MatchmakingSucceeded event. WITH_QUEUE - FlexMatch forms matches and uses the
    specified Amazon GameLift Servers queue to start a game session for the match."""


class MatchmakingConfigurationDict(TypedDict):
    name: NotRequired[str]
    configuration_arn: NotRequired[str]
    description: NotRequired[str]
    game_session_queue_arns: NotRequired[list[str]]
    request_timeout_seconds: NotRequired[int]
    acceptance_timeout_seconds: NotRequired[int]
    acceptance_required: NotRequired[bool]
    rule_set_name: NotRequired[str]
    rule_set_arn: NotRequired[str]
    notification_target: NotRequired[str]
    additional_player_count: NotRequired[int]
    custom_event_data: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    game_properties: NotRequired[list[GamePropertyDict]]
    game_session_data: NotRequired[str]
    backfill_mode: NotRequired[BackfillModeMatchmakingConfigurationOrStr]
    flex_match_mode: NotRequired[FlexMatchModeOrStr]
