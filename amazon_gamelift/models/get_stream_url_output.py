from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_configuration import DisplayConfiguration, DisplayConfigurationDict
from .enums.protocol_amazon_game_lift_streamurls_api import ProtocolAmazonGameLiftStreamurlsApiOrStr
from .enums.status_amazon_game_lift_streamurls_api import StatusAmazonGameLiftStreamurlsApiOrStr
from .enums.status_reason_amazon_game_lift_streamurls_api import StatusReasonAmazonGameLiftStreamurlsApiOrStr
from .stream_session_summary_amazon_game_lift_streamurls_api import (
    StreamSessionSummaryAmazonGameLiftStreamurlsApi,
    StreamSessionSummaryAmazonGameLiftStreamurlsApiDict,
)


class GetStreamUrlOutput(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) that uniquely identifies the stream URL across all Amazon Web Services Regions.
    Format is arn:aws:gameliftstreams:[AWS Region]:[AWS account]:streamurl/[stream group resource ID]/[stream URL
    resource ID]."""

    stream_url_id: Optional[str] = Field(default=UNSET, alias="StreamUrlId")
    """The unique identifier for the stream URL resource, for example su-1AB2C3De4."""

    stream_url: Optional[str] = Field(default=UNSET, alias="StreamUrl")
    """The shareable stream URL. Distribute this URL to end users so that they can start and play a stream session in a
    hosted web player. Treat the stream URL as a secret. Anyone who has it can start a stream session until the stream
    URL expires, is revoked, or reaches its usage limit."""

    status: Optional[StatusAmazonGameLiftStreamurlsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the stream URL. Possible statuses include the following: ACTIVE: The stream URL is valid
    and can start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start stream
    sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions. LIMIT_REACHED: The stream URL
    has been used the maximum number of times and can no longer start stream sessions."""

    status_reason: Optional[StatusReasonAmazonGameLiftStreamurlsApiOrStr] = Field(default=UNSET, alias="StatusReason")
    """Additional information about why the stream URL is in its current status. Amazon GameLift Streams populates this
    value when the status is REVOKED. Possible values include the following: userRevoked: You revoked the stream URL.
    revokedAndTerminatingSessions: You revoked the stream URL and Amazon GameLift Streams is ending its running stream
    sessions. revokedAndSessionsTerminated: You revoked the stream URL and its running stream sessions have ended.
    streamGroupDeleted: The stream group was deleted, which revoked the stream URL. applicationDeleted: The application
    was deleted, which revoked the"""

    expires_at: Optional[str] = Field(default=UNSET, alias="ExpiresAt")
    """The date and time when the stream URL expires and stops accepting new stream sessions. Timestamps are expressed
    using in ISO8601 format, such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    usage_limit: Optional[int] = Field(default=UNSET, alias="UsageLimit")
    """The maximum number of times the stream URL can start a stream session."""

    remaining_uses: Optional[int] = Field(default=UNSET, alias="RemainingUses")
    """The number of times the stream URL can still be used to start a stream session."""

    stream_group_arn: Optional[str] = Field(default=UNSET, alias="StreamGroupArn")
    """The stream group that runs the stream sessions. This value is an Amazon Resource Name (ARN) that uniquely
    identifies the stream group resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4."""

    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The application that runs in the stream sessions. This value is an Amazon Resource Name (ARN) that uniquely
    identifies the application resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""

    protocol: Optional[ProtocolAmazonGameLiftStreamurlsApiOrStr] = Field(default=UNSET, alias="Protocol")
    """The data transport protocol used for stream sessions started from this stream URL."""

    locations: Optional[list[str]] = Field(default=UNSET, alias="Locations")
    """The list of locations, in order of preference, where Amazon GameLift Streams places the stream session. For a
    complete list of locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the
    Amazon GameLift Streams Developer Guide."""

    session_length_seconds: Optional[int] = Field(default=UNSET, alias="SessionLengthSeconds")
    """The maximum length of time, in seconds, that a stream session started from this stream URL can run."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The descriptive label for the stream URL."""

    additional_launch_args: Optional[list[str]] = Field(default=UNSET, alias="AdditionalLaunchArgs")
    """The command-line arguments passed to the application when a stream session starts."""

    additional_environment_variables: Optional[dict[str, str]] = Field(
        default=UNSET, alias="AdditionalEnvironmentVariables"
    )
    """The environment variables made available to the application when a stream session starts."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that Amazon GameLift Streams assumes during stream sessions
    started from this stream URL. For more information, see Provide AWS credentials to your streaming application in the
    Amazon GameLift Streams Developer Guide."""

    display_configuration: Optional[DisplayConfiguration] = Field(default=UNSET, alias="DisplayConfiguration")
    stream_sessions: Optional[list[StreamSessionSummaryAmazonGameLiftStreamurlsApi]] = Field(
        default=UNSET, alias="StreamSessions"
    )
    """A list of the stream sessions that have been started through this stream URL."""


class GetStreamUrlOutputDict(TypedDict):
    arn: str
    stream_url_id: NotRequired[str]
    stream_url: NotRequired[str]
    status: NotRequired[StatusAmazonGameLiftStreamurlsApiOrStr]
    status_reason: NotRequired[StatusReasonAmazonGameLiftStreamurlsApiOrStr]
    expires_at: NotRequired[str]
    created_at: NotRequired[str]
    usage_limit: NotRequired[int]
    remaining_uses: NotRequired[int]
    stream_group_arn: NotRequired[str]
    application_arn: NotRequired[str]
    protocol: NotRequired[ProtocolAmazonGameLiftStreamurlsApiOrStr]
    locations: NotRequired[list[str]]
    session_length_seconds: NotRequired[int]
    description: NotRequired[str]
    additional_launch_args: NotRequired[list[str]]
    additional_environment_variables: NotRequired[dict[str, str]]
    role_arn: NotRequired[str]
    display_configuration: NotRequired[DisplayConfigurationDict]
    stream_sessions: NotRequired[list[StreamSessionSummaryAmazonGameLiftStreamurlsApiDict]]
