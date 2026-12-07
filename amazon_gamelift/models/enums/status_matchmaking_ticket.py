from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMatchmakingTicket(str, Enum):
    """Current status of the matchmaking request. QUEUED -- The matchmaking request has been received and is currently
    waiting to be processed. SEARCHING -- The matchmaking request is currently being processed. REQUIRES_ACCEPTANCE -- A
    match has been proposed and the players must accept the match. This status is used only with requests that use a
    matchmaking configuration with a player acceptance requirement. PLACING -- The FlexMatch engine has matched players
    and is in the process of placing a new game session for the match. COMPLETED -- Players have been matched and a game
    session is ready to host"""

    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PLACING = "PLACING"
    QUEUED = "QUEUED"
    REQUIRES_ACCEPTANCE = "REQUIRES_ACCEPTANCE"
    SEARCHING = "SEARCHING"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusMatchmakingTicketOrStr: TypeAlias = Annotated[
    StatusMatchmakingTicket | str, open_enum_validator(StatusMatchmakingTicket)
]
