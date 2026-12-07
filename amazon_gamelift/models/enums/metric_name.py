from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricName(str, Enum):
    """Name of the Amazon GameLift Servers-defined metric that is used to trigger a scaling adjustment. For detailed
    descriptions of fleet metrics, see Monitor Amazon GameLift Servers with Amazon CloudWatch. ActivatingGameSessions --
    Game sessions in the process of being created. ActiveGameSessions -- Game sessions that are currently running.
    ActiveInstances -- Fleet instances that are currently running at least one game session. AvailableGameSessions --
    Additional game sessions that a fleet could host simultaneously, given current capacity. AvailablePlayerSessions --
    Empty player slots in currently"""

    ACTIVATING_GAME_SESSIONS = "ActivatingGameSessions"
    ACTIVE_GAME_SESSIONS = "ActiveGameSessions"
    ACTIVE_INSTANCES = "ActiveInstances"
    AVAILABLE_GAME_SESSIONS = "AvailableGameSessions"
    AVAILABLE_PLAYER_SESSIONS = "AvailablePlayerSessions"
    CURRENT_PLAYER_SESSIONS = "CurrentPlayerSessions"
    IDLE_INSTANCES = "IdleInstances"
    PERCENT_AVAILABLE_GAME_SESSIONS = "PercentAvailableGameSessions"
    PERCENT_IDLE_INSTANCES = "PercentIdleInstances"
    QUEUE_DEPTH = "QueueDepth"
    WAIT_TIME = "WaitTime"
    CONCURRENT_ACTIVATABLE_GAME_SESSIONS = "ConcurrentActivatableGameSessions"

    __str__ = str.__str__


MetricNameOrStr: TypeAlias = Annotated[MetricName | str, open_enum_validator(MetricName)]
