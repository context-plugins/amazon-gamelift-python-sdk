from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGameSession(str, Enum):
    """Current status of the game session. A game session must have an ACTIVE status to have player sessions."""

    ACTIVE = "ACTIVE"
    ACTIVATING = "ACTIVATING"
    TERMINATED = "TERMINATED"
    TERMINATING = "TERMINATING"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusGameSessionOrStr: TypeAlias = Annotated[StatusGameSession | str, open_enum_validator(StatusGameSession)]
