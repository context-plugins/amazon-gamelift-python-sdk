from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPlayerSession(str, Enum):
    """Current status of the player session. Possible player session statuses include the following: RESERVED -- The
    player session request has been received, but the player has not yet connected to the server process and/or been
    validated. ACTIVE -- The player has been validated by the server process and is currently connected. COMPLETED --
    The player connection has been dropped. TIMEDOUT -- A player session request was received, but the player did not
    connect and/or was not validated within the timeout limit (60 seconds)."""

    RESERVED = "RESERVED"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    TIMEDOUT = "TIMEDOUT"

    __str__ = str.__str__


StatusPlayerSessionOrStr: TypeAlias = Annotated[StatusPlayerSession | str, open_enum_validator(StatusPlayerSession)]
