from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_configuration import DisplayConfiguration, DisplayConfigurationDict


class StreamgroupsStreamurlsRequest(SdkBaseModel):
    application_identifier: str = Field(alias="ApplicationIdentifier")
    """An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6. This application
    must be associated with the stream group."""

    protocol: Literal["WebRTC"] = Field(default="WebRTC", alias="Protocol")
    """The data transport protocol for the stream session. Amazon GameLift Streams supports WebRTC."""

    url_expires_after_minutes: int = Field(alias="UrlExpiresAfterMinutes")
    """The number of minutes after creation that the stream URL remains valid. After this period, the status of the
    stream URL changes to EXPIRED and it can no longer start stream sessions. The minimum is 1 minute. For the maximum,
    see Regions, quotas, and limitations in the Amazon GameLift Streams Developer Guide."""

    usage_limit: Optional[int] = Field(default=UNSET, alias="UsageLimit")
    """The maximum number of times the stream URL can start a stream session. Each successful use reduces the remaining
    uses by one. The minimum is 1, and the default is 1. For the maximum, see Regions, quotas, and limitations in the
    Amazon GameLift Streams Developer Guide."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A descriptive label for the stream URL."""

    locations: list[str] = Field(alias="Locations")
    """A list of locations, in order of preference, where Amazon GameLift Streams can place the stream session. Specify
    each location by its Amazon Web Services Region code, for example us-east-1. For a complete list of locations that
    Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the Amazon GameLift Streams Developer
    Guide."""

    session_length_seconds: Optional[int] = Field(default=UNSET, alias="SessionLengthSeconds")
    """The maximum length of time, in seconds, that a stream session started from this stream URL can run. Valid values
    are 1-86400 seconds (1 second to 24 hours). The default is 43200 seconds (12 hours)."""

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

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that Amazon GameLift Streams assumes during stream sessions
    started from this stream URL. For more information, see Provide AWS credentials to your streaming application in the
    Amazon GameLift Streams Developer Guide."""

    display_configuration: Optional[DisplayConfiguration] = Field(default=UNSET, alias="DisplayConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure this request is idempotent. If you retry a request
    with the same ClientToken, Amazon GameLift Streams returns the original response without performing the operation
    again."""


class StreamgroupsStreamurlsRequestDict(TypedDict):
    application_identifier: str
    protocol: Literal["WebRTC"]
    url_expires_after_minutes: int
    usage_limit: NotRequired[int]
    description: NotRequired[str]
    locations: list[str]
    session_length_seconds: NotRequired[int]
    additional_launch_args: NotRequired[list[str]]
    additional_environment_variables: NotRequired[dict[str, str]]
    role_arn: NotRequired[str]
    display_configuration: NotRequired[DisplayConfigurationDict]
    client_token: NotRequired[str]
