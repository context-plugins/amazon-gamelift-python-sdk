from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_configuration import DisplayConfiguration, DisplayConfigurationDict
from .enums.protocol_amazon_game_lift_streamsessions_api import ProtocolAmazonGameLiftStreamsessionsApiOrStr
from .enums.status_activating import StatusActivatingOrStr
from .enums.status_reason_amazon_game_lift_streamsessions_api import StatusReasonAmazonGameLiftStreamsessionsApiOrStr
from .export_files_metadata import ExportFilesMetadata, ExportFilesMetadataDict
from .performance_stats_configuration import PerformanceStatsConfiguration, PerformanceStatsConfigurationDict


class StartStreamSessionOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) that's assigned to a stream session resource. When combined with the stream group
    resource ID, this value uniquely identifies the stream session across all Amazon Web Services Regions. Format is
    arn:aws:gameliftstreams:[AWS Region]:[AWS account]:streamsession/[stream group resource ID]/[stream session resource
    ID]."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable label for the stream session. You can update this value at any time."""

    stream_group_id: Optional[str] = Field(default=UNSET, alias="StreamGroupId")
    """The unique identifier for the Amazon GameLift Streams stream group that is hosting the stream session. Format
    example: sg-1AB2C3De4."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """An opaque, unique identifier for an end-user, defined by the developer."""

    status: Optional[StatusActivatingOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the stream session. A stream session is ready for a client to connect when in ACTIVE
    status. ACTIVATING: The stream session is starting and preparing to stream. ACTIVE: The stream session is ready and
    waiting for a client connection. A client has ConnectionTimeoutSeconds (specified in StartStreamSession) from when
    the session reaches ACTIVE state to establish a connection. If no client connects within this timeframe, the session
    automatically terminates. CONNECTED: The stream session has a connected client. A session will automatically
    terminate if there is no user input"""

    status_reason: Optional[StatusReasonAmazonGameLiftStreamsessionsApiOrStr] = Field(
        default=UNSET, alias="StatusReason"
    )
    """A short description of the reason the stream session is in ERROR status or TERMINATED status. ERROR status
    reasons: applicationLogS3DestinationError: Could not write the application log to the Amazon S3 bucket that is
    configured for the streaming application. Make sure the bucket still exists. internalError: An internal service
    error occurred. Start a new stream session to continue streaming. invalidSignalRequest: The WebRTC signal request
    that was sent is not valid. When starting or reconnecting to a stream session, use generateSignalRequest in the
    Amazon GameLift Streams Web SDK to generate"""

    protocol: Optional[ProtocolAmazonGameLiftStreamsessionsApiOrStr] = Field(default=UNSET, alias="Protocol")
    """The data transfer protocol in use with the stream session."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The location where Amazon GameLift Streams hosts and streams your application. For example, us-east-1. For a
    complete list of locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the
    Amazon GameLift Streams Developer Guide."""

    signal_request: Optional[str] = Field(default=UNSET, alias="SignalRequest")
    """The WebRTC ICE offer string that a client generates to initiate a connection to the stream session."""

    signal_response: Optional[str] = Field(default=UNSET, alias="SignalResponse")
    """The WebRTC answer string that the stream server generates in response to the SignalRequest."""

    connection_timeout_seconds: Optional[int] = Field(default=UNSET, alias="ConnectionTimeoutSeconds")
    """The length of time that Amazon GameLift Streams should wait for a client to connect or reconnect to the stream
    session. This time span starts when the stream session reaches ACTIVE or PENDING_CLIENT_RECONNECTION state. If no
    client connects (or reconnects) before the timeout, Amazon GameLift Streams terminates the stream session."""

    session_length_seconds: Optional[int] = Field(default=UNSET, alias="SessionLengthSeconds")
    """The maximum duration of a session. Amazon GameLift Streams will automatically terminate a session after this
    amount of time has elapsed, regardless of any existing client connections."""

    additional_launch_args: Optional[list[str]] = Field(default=UNSET, alias="AdditionalLaunchArgs")
    """A list of CLI arguments that are sent to the streaming server when a stream session launches. You can use this to
    configure the application or stream session details. You can also provide custom arguments that Amazon GameLift
    Streams passes to your game client. AdditionalEnvironmentVariables and AdditionalLaunchArgs have similar purposes.
    AdditionalEnvironmentVariables passes data using environment variables; while AdditionalLaunchArgs passes data using
    command-line arguments."""

    additional_environment_variables: Optional[dict[str, str]] = Field(
        default=UNSET, alias="AdditionalEnvironmentVariables"
    )
    """A set of options that you can use to control the stream session runtime environment, expressed as a set of
    key-value pairs. You can use this to configure the application or stream session details. You can also provide
    custom environment variables that Amazon GameLift Streams passes to your game client. If you want to debug your
    application with environment variables, we recommend that you do so in a local environment outside of Amazon
    GameLift Streams. For more information, refer to the Compatibility Guidance in the troubleshooting section of the
    Developer Guide. AdditionalEnvironmentVariables"""

    performance_stats_configuration: Optional[PerformanceStatsConfiguration] = Field(
        default=UNSET, alias="PerformanceStatsConfiguration"
    )
    log_file_location_uri: Optional[str] = Field(default=UNSET, alias="LogFileLocationUri")
    """Access location for log files that your content generates during a stream session. These log files are uploaded
    to cloud storage location at the end of a stream session. The Amazon GameLift Streams application resource defines
    which log files to upload."""

    web_sdk_protocol_url: Optional[str] = Field(default=UNSET, alias="WebSdkProtocolUrl")
    """The URL of an S3 bucket that stores Amazon GameLift Streams WebSDK files. The URL is used to establish connection
    with the client."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The application streaming in this session. This value is an Amazon Resource Name (ARN) that uniquely identifies
    the application resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""

    export_files_metadata: Optional[ExportFilesMetadata] = Field(default=UNSET, alias="ExportFilesMetadata")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the AWS Identity and Access Management (IAM) role that Amazon GameLift Streams assumes on behalf of
    your application during the stream session."""

    display_configuration: Optional[DisplayConfiguration] = Field(default=UNSET, alias="DisplayConfiguration")


class StartStreamSessionOutputDict(TypedDict):
    arn: NotRequired[str]
    description: NotRequired[str]
    stream_group_id: NotRequired[str]
    user_id: NotRequired[str]
    status: NotRequired[StatusActivatingOrStr]
    status_reason: NotRequired[StatusReasonAmazonGameLiftStreamsessionsApiOrStr]
    protocol: NotRequired[ProtocolAmazonGameLiftStreamsessionsApiOrStr]
    location: NotRequired[str]
    signal_request: NotRequired[str]
    signal_response: NotRequired[str]
    connection_timeout_seconds: NotRequired[int]
    session_length_seconds: NotRequired[int]
    additional_launch_args: NotRequired[list[str]]
    additional_environment_variables: NotRequired[dict[str, str]]
    performance_stats_configuration: NotRequired[PerformanceStatsConfigurationDict]
    log_file_location_uri: NotRequired[str]
    web_sdk_protocol_url: NotRequired[str]
    last_updated_at: NotRequired[str]
    created_at: NotRequired[str]
    application_arn: NotRequired[str]
    export_files_metadata: NotRequired[ExportFilesMetadataDict]
    role_arn: NotRequired[str]
    display_configuration: NotRequired[DisplayConfigurationDict]
