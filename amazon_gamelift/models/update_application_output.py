from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_reason_amazon_game_lift_applications_api import StatusReasonAmazonGameLiftApplicationsApiOrStr
from .enums.status_variant_ltvzng import StatusVariantLtvzngOrStr
from .replication_status import ReplicationStatus, ReplicationStatusDict
from .runtime_environment import RuntimeEnvironment, RuntimeEnvironmentDict


class UpdateApplicationOutput(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) that's assigned to an application resource and uniquely identifies it across all
    Amazon Web Services Regions. Format is arn:aws:gameliftstreams:[AWS Region]:[AWS account]:application/[resource
    ID]."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable label for the application. You can edit this value."""

    runtime_environment: Optional[RuntimeEnvironment] = Field(default=UNSET, alias="RuntimeEnvironment")
    executable_path: Optional[str] = Field(default=UNSET, alias="ExecutablePath")
    """The relative path and file name of the executable file that launches the content for streaming."""

    application_log_paths: Optional[list[str]] = Field(default=UNSET, alias="ApplicationLogPaths")
    """Locations of log files that your content generates during a stream session. Amazon GameLift Streams uploads log
    files to the Amazon S3 bucket that you specify in ApplicationLogOutputUri at the end of a stream session. To
    retrieve stored log files, call GetStreamSession and get the LogFileLocationUri."""

    application_log_output_uri: Optional[str] = Field(default=UNSET, alias="ApplicationLogOutputUri")
    """An Amazon S3 URI to a bucket where you would like Amazon GameLift Streams to save application logs. Required if
    you specify one or more ApplicationLogPaths."""

    application_source_uri: Optional[str] = Field(default=UNSET, alias="ApplicationSourceUri")
    """The original Amazon S3 location of uploaded stream content for the application."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique ID value that is assigned to the resource when it's created. Format example: a-9ZY8X7Wv6."""

    status: Optional[StatusVariantLtvzngOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the application resource. Possible statuses include the following: INITIALIZED: Amazon
    GameLift Streams has received the request and is initiating the work flow to create an application. PROCESSING: The
    create application work flow is in process. Amazon GameLift Streams is copying the content and caching for future
    deployment in a stream group. READY: The application is ready to deploy in a stream group. ERROR: An error occurred
    when setting up the application. See StatusReason for more information. DELETING: Amazon GameLift Streams is in the
    process of deleting the appli"""

    status_reason: Optional[StatusReasonAmazonGameLiftApplicationsApiOrStr] = Field(default=UNSET, alias="StatusReason")
    """A short description of the status reason when the application is in ERROR status."""

    replication_statuses: Optional[list[ReplicationStatus]] = Field(default=UNSET, alias="ReplicationStatuses")
    """A set of replication statuses for each location."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    associated_stream_groups: Optional[list[str]] = Field(default=UNSET, alias="AssociatedStreamGroups")
    """A set of stream groups that this application is associated with. You can use any of these stream groups to stream
    your application. This value is a set of Amazon Resource Names (ARNs) that uniquely identify stream group resources.
    Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4."""


class UpdateApplicationOutputDict(TypedDict):
    arn: str
    description: NotRequired[str]
    runtime_environment: NotRequired[RuntimeEnvironmentDict]
    executable_path: NotRequired[str]
    application_log_paths: NotRequired[list[str]]
    application_log_output_uri: NotRequired[str]
    application_source_uri: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[StatusVariantLtvzngOrStr]
    status_reason: NotRequired[StatusReasonAmazonGameLiftApplicationsApiOrStr]
    replication_statuses: NotRequired[list[ReplicationStatusDict]]
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    associated_stream_groups: NotRequired[list[str]]
