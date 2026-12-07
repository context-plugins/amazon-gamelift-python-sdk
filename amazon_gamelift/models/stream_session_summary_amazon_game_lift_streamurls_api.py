from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_stream_session_summary import ProtocolStreamSessionSummaryOrStr
from .enums.status_reason_stream_session_summary import StatusReasonStreamSessionSummaryOrStr
from .enums.status_stream_session_summary import StatusStreamSessionSummaryOrStr
from .export_files_metadata_amazon_game_lift_streamurls_api import (
    ExportFilesMetadataAmazonGameLiftStreamurlsApi,
    ExportFilesMetadataAmazonGameLiftStreamurlsApiDict,
)


class StreamSessionSummaryAmazonGameLiftStreamurlsApi(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """An Amazon Resource Name (ARN) that uniquely identifies the stream session resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """An opaque, unique identifier for an end-user, defined by the developer."""

    status: Optional[StatusStreamSessionSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the stream session resource. ACTIVATING: The stream session is starting and preparing to
    stream. ACTIVE: The stream session is ready and waiting for a client connection. A client has
    ConnectionTimeoutSeconds (specified in StartStreamSession) from when the session reaches ACTIVE state to establish a
    connection. If no client connects within this timeframe, the session automatically terminates. CONNECTED: The stream
    session has a connected client. A session will automatically terminate if there is no user input for 60 minutes, or
    if the maximum length of a session specified"""

    status_reason: Optional[StatusReasonStreamSessionSummaryOrStr] = Field(default=UNSET, alias="StatusReason")
    """A short description of the reason the stream session is in ERROR status or TERMINATED status. ERROR status
    reasons: applicationLogS3DestinationError: Could not write the application log to the Amazon S3 bucket that is
    configured for the streaming application. Make sure the bucket still exists. internalError: An internal service
    error occurred. Start a new stream session to continue streaming. invalidSignalRequest: The WebRTC signal request
    that was sent is not valid. When starting or reconnecting to a stream session, use generateSignalRequest in the
    Amazon GameLift Streams Web SDK to generate"""

    protocol: Optional[ProtocolStreamSessionSummaryOrStr] = Field(default=UNSET, alias="Protocol")
    """The data transfer protocol in use with the stream session."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """An Amazon Resource Name (ARN) that uniquely identifies the application resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""

    export_files_metadata: Optional[ExportFilesMetadataAmazonGameLiftStreamurlsApi] = Field(
        default=UNSET, alias="ExportFilesMetadata"
    )
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The location where Amazon GameLift Streams hosts and streams your application. For example, us-east-1. For a
    complete list of locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the
    Amazon GameLift Streams Developer Guide."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the AWS Identity and Access Management (IAM) role that Amazon GameLift Streams assumes on behalf of
    your application during the stream session."""


class StreamSessionSummaryAmazonGameLiftStreamurlsApiDict(TypedDict):
    arn: NotRequired[str]
    user_id: NotRequired[str]
    status: NotRequired[StatusStreamSessionSummaryOrStr]
    status_reason: NotRequired[StatusReasonStreamSessionSummaryOrStr]
    protocol: NotRequired[ProtocolStreamSessionSummaryOrStr]
    last_updated_at: NotRequired[str]
    created_at: NotRequired[str]
    application_arn: NotRequired[str]
    export_files_metadata: NotRequired[ExportFilesMetadataAmazonGameLiftStreamurlsApiDict]
    location: NotRequired[str]
    role_arn: NotRequired[str]
