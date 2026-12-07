from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReason(str, Enum):
    """Provides additional information about game session status. INTERRUPTED -- The game session was hosted on an EC2
    Spot instance that was reclaimed, causing the active game session to be stopped. TRIGGERED_ON_PROCESS_TERMINATE –
    The game session was stopped by calling TerminateGameSession with the termination mode TRIGGER_ON_PROCESS_TERMINATE.
    FORCE_TERMINATED – The game session was stopped by calling TerminateGameSession with the termination mode
    FORCE_TERMINATE."""

    INTERRUPTED = "INTERRUPTED"
    TRIGGERED_ON_PROCESS_TERMINATE = "TRIGGERED_ON_PROCESS_TERMINATE"
    FORCE_TERMINATED = "FORCE_TERMINATED"

    __str__ = str.__str__


StatusReasonOrStr: TypeAlias = Annotated[StatusReason | str, open_enum_validator(StatusReason)]
