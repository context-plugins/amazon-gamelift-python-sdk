from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_configuration import DisplayConfiguration, DisplayConfigurationDict
from .performance_stats_configuration import PerformanceStatsConfiguration, PerformanceStatsConfigurationDict


class StreamgroupsStreamsessionsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique identifier that represents a client request. The request is idempotent, which ensures that an API
    request completes only once. When users send a request, Amazon GameLift Streams automatically populates this
    field."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable label for the stream session. You can update this value later."""

    protocol: Literal["WebRTC"] = Field(default="WebRTC", alias="Protocol")
    """The data transport protocol to use for the stream session."""

    signal_request: str = Field(alias="SignalRequest")
    """A WebRTC ICE offer string to use when initializing a WebRTC connection. Typically, the offer is a very long JSON
    string. Provide the string as a text value in quotes. Amazon GameLift Streams also supports setting the field to
    "NO_CLIENT_CONNECTION". This will create a session without needing any browser request or Web SDK integration. The
    session starts up as usual and waits for a reconnection from a browser, which is accomplished using
    CreateStreamSessionConnection."""

    application_identifier: str = Field(alias="ApplicationIdentifier")
    """An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """An opaque, unique identifier for an end-user, defined by the developer."""

    locations: Optional[list[str]] = Field(default=UNSET, alias="Locations")
    """A list of locations, in order of priority, where you want Amazon GameLift Streams to start a stream from. For
    example, us-east-1. Amazon GameLift Streams selects the location with the next available capacity to start a single
    stream session in. If this value is empty, Amazon GameLift Streams attempts to start a stream session in the primary
    location. For a complete list of locations that Amazon GameLift Streams supports, refer to Regions, quotas, and
    limitations in the Amazon GameLift Streams Developer Guide."""

    connection_timeout_seconds: Optional[int] = Field(default=UNSET, alias="ConnectionTimeoutSeconds")
    """Length of time (in seconds) that Amazon GameLift Streams should wait for a client to connect or reconnect to the
    stream session. Applies to both connection and reconnection scenarios. This time span starts when the stream session
    reaches ACTIVE state. If no client connects before the timeout, Amazon GameLift Streams terminates the stream
    session. Default value is 120."""

    session_length_seconds: Optional[int] = Field(default=UNSET, alias="SessionLengthSeconds")
    """The maximum duration of a session. Amazon GameLift Streams will automatically terminate a session after this
    amount of time has elapsed, regardless of any existing client connections. Default value is 43200 (12 hours)."""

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
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of an AWS Identity and Access Management (IAM) role that Amazon GameLift Streams assumes on your behalf
    during the stream session. The role grants Amazon GameLift Streams permission to obtain temporary credentials for
    your application. The role's trust policy must allow the gameliftstreams.amazonaws.com service principal to assume
    it. The role name must start with GameLiftStreams-."""

    display_configuration: Optional[DisplayConfiguration] = Field(default=UNSET, alias="DisplayConfiguration")


class StreamgroupsStreamsessionsRequestDict(TypedDict):
    client_token: NotRequired[str]
    description: NotRequired[str]
    protocol: Literal["WebRTC"]
    signal_request: str
    application_identifier: str
    user_id: NotRequired[str]
    locations: NotRequired[list[str]]
    connection_timeout_seconds: NotRequired[int]
    session_length_seconds: NotRequired[int]
    additional_launch_args: NotRequired[list[str]]
    additional_environment_variables: NotRequired[dict[str, str]]
    performance_stats_configuration: NotRequired[PerformanceStatsConfigurationDict]
    role_arn: NotRequired[str]
    display_configuration: NotRequired[DisplayConfigurationDict]
