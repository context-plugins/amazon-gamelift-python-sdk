from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_configuration import FilterConfiguration, FilterConfigurationDict
from .game_session_queue_destination import GameSessionQueueDestination, GameSessionQueueDestinationDict
from .log_delivery_destination import LogDeliveryDestination, LogDeliveryDestinationDict
from .player_latency_policy import PlayerLatencyPolicy, PlayerLatencyPolicyDict
from .priority_configuration import PriorityConfiguration, PriorityConfigurationDict


class UpdateGameSessionQueueInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive label that is associated with game session queue. Queue names must be unique within each Region.
    You can use either the queue ID or ARN value."""

    timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="TimeoutInSeconds")
    """The maximum time, in seconds, that a new game session placement request remains in the queue. When a request
    exceeds this time, the game session placement changes to a TIMED_OUT status. The minimum value is 10 and the maximum
    value is 600."""

    player_latency_policies: Optional[list[PlayerLatencyPolicy]] = Field(default=UNSET, alias="PlayerLatencyPolicies")
    """A set of policies that enforce a sliding cap on player latency when processing game sessions placement requests.
    Use multiple policies to gradually relax the cap over time if Amazon GameLift Servers can't make a placement.
    Policies are evaluated in order starting with the lowest maximum latency value. When updating policies, provide a
    complete collection of policies."""

    destinations: Optional[list[GameSessionQueueDestination]] = Field(default=UNSET, alias="Destinations")
    """A list of fleets and/or fleet aliases that can be used to fulfill game session placement requests in the queue.
    Destinations are identified by either a fleet ARN or a fleet alias ARN, and are listed in order of placement
    preference. When updating this list, provide a complete list of destinations."""

    filter_configuration: Optional[FilterConfiguration] = Field(default=UNSET, alias="FilterConfiguration")
    priority_configuration: Optional[PriorityConfiguration] = Field(default=UNSET, alias="PriorityConfiguration")
    custom_event_data: Optional[str] = Field(default=UNSET, alias="CustomEventData")
    """Information to be added to all events that are related to this game session queue."""

    notification_target: Optional[str] = Field(default=UNSET, alias="NotificationTarget")
    """An SNS topic ARN that is set up to receive game session placement notifications. See Setting up notifications for
    game session placement."""

    add_log_delivery_destinations: Optional[list[LogDeliveryDestination]] = Field(
        default=UNSET, alias="AddLogDeliveryDestinations"
    )
    """Log delivery destinations to add to the queue's log configuration (LogConfiguration)."""

    remove_log_delivery_destinations: Optional[list[LogDeliveryDestination]] = Field(
        default=UNSET, alias="RemoveLogDeliveryDestinations"
    )
    """Log delivery destinations to remove from the queue's log configuration (LogConfiguration)."""


class UpdateGameSessionQueueInputDict(TypedDict):
    name: str
    timeout_in_seconds: NotRequired[int]
    player_latency_policies: NotRequired[list[PlayerLatencyPolicyDict]]
    destinations: NotRequired[list[GameSessionQueueDestinationDict]]
    filter_configuration: NotRequired[FilterConfigurationDict]
    priority_configuration: NotRequired[PriorityConfigurationDict]
    custom_event_data: NotRequired[str]
    notification_target: NotRequired[str]
    add_log_delivery_destinations: NotRequired[list[LogDeliveryDestinationDict]]
    remove_log_delivery_destinations: NotRequired[list[LogDeliveryDestinationDict]]
