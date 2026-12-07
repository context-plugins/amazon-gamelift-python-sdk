from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStreamSessionSummary(str, Enum):
    """The current status of the stream session resource. ACTIVATING: The stream session is starting and preparing to
    stream. ACTIVE: The stream session is ready and waiting for a client connection. A client has
    ConnectionTimeoutSeconds (specified in StartStreamSession) from when the session reaches ACTIVE state to establish a
    connection. If no client connects within this timeframe, the session automatically terminates. CONNECTED: The stream
    session has a connected client. A session will automatically terminate if there is no user input for 60 minutes, or
    if the maximum length of a session specified"""

    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    CONNECTED = "CONNECTED"
    PENDING_CLIENT_RECONNECTION = "PENDING_CLIENT_RECONNECTION"
    RECONNECTING = "RECONNECTING"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusStreamSessionSummaryOrStr: TypeAlias = Annotated[
    StatusStreamSessionSummary | str, open_enum_validator(StatusStreamSessionSummary)
]
