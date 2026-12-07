from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.backfill_mode import BackfillModeOrStr
from .enums.flex_match_mode import FlexMatchModeOrStr
from .game_property import GameProperty, GamePropertyDict
from .tag_model import TagModel, TagModelDict


class CreateMatchmakingConfigurationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique identifier for the matchmaking configuration. This name is used to identify the configuration associated
    with a matchmaking request or ticket."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable description of the matchmaking configuration."""

    game_session_queue_arns: Optional[list[str]] = Field(default=UNSET, alias="GameSessionQueueArns")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers game session queue resource and
    uniquely identifies it. ARNs are unique across all Regions. Format is arn:aws:gamelift:::gamesessionqueue/. Queues
    can be located in any Region. Queues are used to start new Amazon GameLift Servers-hosted game sessions for matches
    that are created with this matchmaking configuration. A matchmaking configuration supports only one queue; if you
    specify more than one ARN, the request fails with an InvalidRequestException. If FlexMatchMode is set to STANDALONE,
    do not set this parameter."""

    request_timeout_seconds: int = Field(alias="RequestTimeoutSeconds")
    """The maximum duration, in seconds, that a matchmaking ticket can remain in process before timing out. Requests
    that fail due to timing out can be resubmitted as needed."""

    acceptance_timeout_seconds: Optional[int] = Field(default=UNSET, alias="AcceptanceTimeoutSeconds")
    """The length of time (in seconds) to wait for players to accept a proposed match, if acceptance is required."""

    acceptance_required: bool = Field(alias="AcceptanceRequired")
    """A flag that determines whether a match that was created with this configuration must be accepted by the matched
    players. To require acceptance, set to TRUE. With this option enabled, matchmaking tickets use the status
    REQUIRES_ACCEPTANCE to indicate when a completed potential match is waiting for player acceptance."""

    rule_set_name: str = Field(alias="RuleSetName")
    """A unique identifier for the matchmaking rule set to use with this configuration. You can use either the rule set
    name or ARN value. A matchmaking configuration can only use rule sets that are defined in the same Region."""

    notification_target: Optional[str] = Field(default=UNSET, alias="NotificationTarget")
    """An SNS topic ARN that is set up to receive matchmaking notifications. See Setting up notifications for
    matchmaking for more information."""

    additional_player_count: Optional[int] = Field(default=UNSET, alias="AdditionalPlayerCount")
    """The number of player slots in a match to keep open for future players. For example, if the configuration's rule
    set specifies a match for a single 12-person team, and the additional player count is set to 2, only 10 players are
    selected for the match. This parameter is not used if FlexMatchMode is set to STANDALONE."""

    custom_event_data: Optional[str] = Field(default=UNSET, alias="CustomEventData")
    """Information to be added to all events related to this matchmaking configuration."""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. This information is added to the new GameSession object that is created for a successful match.
    This parameter is not used if FlexMatchMode is set to STANDALONE. Avoid using periods (".") in property keys if you
    plan to search for game sessions by properties. Property keys containing periods cannot be searched and will be
    filtered out from search results due to search index limitations. If you use SearchGameSessions API, there is a
    limit of 500 game property keys across"""

    game_session_data: Optional[str] = Field(default=UNSET, alias="GameSessionData")
    """A set of custom game session properties, formatted as a single string value. This data is passed to a game server
    process with a request to start a new game session. For more information, see Start a game session. This information
    is added to the new GameSession object that is created for a successful match. This parameter is not used if
    FlexMatchMode is set to STANDALONE."""

    backfill_mode: Optional[BackfillModeOrStr] = Field(default=UNSET, alias="BackfillMode")
    """The method used to backfill game sessions that are created with this matchmaking configuration. Specify MANUAL
    when your game manages backfill requests manually or does not use the match backfill feature. Specify AUTOMATIC to
    have Amazon GameLift Servers create a backfill request whenever a game session has one or more open slots. Learn
    more about manual and automatic backfill in Backfill Existing Games with FlexMatch. Automatic backfill is not
    available when FlexMatchMode is set to STANDALONE."""

    flex_match_mode: Optional[FlexMatchModeOrStr] = Field(default=UNSET, alias="FlexMatchMode")
    """Indicates whether this matchmaking configuration is being used with Amazon GameLift Servers hosting or as a
    standalone matchmaking solution. STANDALONE - FlexMatch forms matches and returns match information, including
    players and team assignments, in a MatchmakingSucceeded event. WITH_QUEUE - FlexMatch forms matches and uses the
    specified Amazon GameLift Servers queue to start a game session for the match."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new matchmaking configuration resource. Tags are developer-defined key-value
    pairs. Tagging Amazon Web Services resources is useful for resource management, access management and cost
    allocation. For more information, see Tagging Amazon Web Services Resources in the Amazon Web Services General
    Reference."""


class CreateMatchmakingConfigurationInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    game_session_queue_arns: NotRequired[list[str]]
    request_timeout_seconds: int
    acceptance_timeout_seconds: NotRequired[int]
    acceptance_required: bool
    rule_set_name: str
    notification_target: NotRequired[str]
    additional_player_count: NotRequired[int]
    custom_event_data: NotRequired[str]
    game_properties: NotRequired[list[GamePropertyDict]]
    game_session_data: NotRequired[str]
    backfill_mode: NotRequired[BackfillModeOrStr]
    flex_match_mode: NotRequired[FlexMatchModeOrStr]
    tags: NotRequired[list[TagModelDict]]
