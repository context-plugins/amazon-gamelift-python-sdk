from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_game_lift_streamurls_api import StatusAmazonGameLiftStreamurlsApiOrStr
from .enums.status_reason_amazon_game_lift_streamurls_api import StatusReasonAmazonGameLiftStreamurlsApiOrStr


class StreamUrlSummary(SdkBaseModel):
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

    session_length_seconds: Optional[int] = Field(default=UNSET, alias="SessionLengthSeconds")
    """The maximum length of time, in seconds, that a stream session started from this stream URL can run."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The descriptive label for the stream URL."""


class StreamUrlSummaryDict(TypedDict):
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
    session_length_seconds: NotRequired[int]
    description: NotRequired[str]
