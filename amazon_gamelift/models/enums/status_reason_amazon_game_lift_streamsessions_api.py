from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAmazonGameLiftStreamsessionsApi(str, Enum):
    """A short description of the reason the stream session is in ERROR status or TERMINATED status. ERROR status
    reasons: applicationLogS3DestinationError: Could not write the application log to the Amazon S3 bucket that is
    configured for the streaming application. Make sure the bucket still exists. internalError: An internal service
    error occurred. Start a new stream session to continue streaming. invalidSignalRequest: The WebRTC signal request
    that was sent is not valid. When starting or reconnecting to a stream session, use generateSignalRequest in the
    Amazon GameLift Streams Web SDK to generate"""

    INTERNAL_ERROR = "internalError"
    INVALID_SIGNAL_REQUEST = "invalidSignalRequest"
    PLACEMENT_TIMEOUT = "placementTimeout"
    APPLICATION_LOG_S3_DESTINATION_ERROR = "applicationLogS3DestinationError"
    ASSUME_ROLE_FAILED = "assumeRoleFailed"
    APPLICATION_EXIT = "applicationExit"
    CONNECTION_TIMEOUT = "connectionTimeout"
    RECONNECTION_TIMEOUT = "reconnectionTimeout"
    MAX_SESSION_LENGTH_TIMEOUT = "maxSessionLengthTimeout"
    IDLE_TIMEOUT = "idleTimeout"
    API_TERMINATED = "apiTerminated"

    __str__ = str.__str__


StatusReasonAmazonGameLiftStreamsessionsApiOrStr: TypeAlias = Annotated[
    StatusReasonAmazonGameLiftStreamsessionsApi | str, open_enum_validator(StatusReasonAmazonGameLiftStreamsessionsApi)
]
