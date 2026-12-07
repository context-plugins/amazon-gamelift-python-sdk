from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActive(str, Enum):
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    CONNECTED = "CONNECTED"
    PENDING_CLIENT_RECONNECTION = "PENDING_CLIENT_RECONNECTION"
    RECONNECTING = "RECONNECTING"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusActiveOrStr: TypeAlias = Annotated[StatusActive | str, open_enum_validator(StatusActive)]
