from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAmazonGameLiftStreamurlsApi(str, Enum):
    """Additional information about why the stream URL is in its current status. Amazon GameLift Streams populates this
    value when the status is REVOKED. Possible values include the following: userRevoked: You revoked the stream URL.
    revokedAndTerminatingSessions: You revoked the stream URL and Amazon GameLift Streams is ending its running stream
    sessions. revokedAndSessionsTerminated: You revoked the stream URL and its running stream sessions have ended.
    streamGroupDeleted: The stream group was deleted, which revoked the stream URL. applicationDeleted: The application
    was deleted, which revoked the"""

    USER_REVOKED = "userRevoked"
    REVOKED_AND_TERMINATING_SESSIONS = "revokedAndTerminatingSessions"
    REVOKED_AND_SESSIONS_TERMINATED = "revokedAndSessionsTerminated"
    STREAM_GROUP_DELETED = "streamGroupDeleted"
    APPLICATION_DELETED = "applicationDeleted"

    __str__ = str.__str__


StatusReasonAmazonGameLiftStreamurlsApiOrStr: TypeAlias = Annotated[
    StatusReasonAmazonGameLiftStreamurlsApi | str, open_enum_validator(StatusReasonAmazonGameLiftStreamurlsApi)
]
