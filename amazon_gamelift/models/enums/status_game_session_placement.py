from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGameSessionPlacement(str, Enum):
    """Current status of the game session placement request. PENDING -- The placement request is in the queue waiting to
    be processed. Game session properties are not yet final. FULFILLED -- A new game session has been successfully
    placed. Game session properties are now final. CANCELLED -- The placement request was canceled. TIMED_OUT -- A new
    game session was not successfully created before the time limit expired. You can resubmit the placement request as
    needed. FAILED -- Amazon GameLift Servers is not able to complete the process of placing the game session. Common
    reasons are the game session te"""

    PENDING = "PENDING"
    FULFILLED = "FULFILLED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusGameSessionPlacementOrStr: TypeAlias = Annotated[
    StatusGameSessionPlacement | str, open_enum_validator(StatusGameSessionPlacement)
]
