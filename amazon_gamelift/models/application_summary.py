from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_game_lift_applications_api import StatusAmazonGameLiftApplicationsApiOrStr
from .runtime_environment import RuntimeEnvironment, RuntimeEnvironmentDict


class ApplicationSummary(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """An Amazon Resource Name (ARN) that's assigned to an application resource and uniquely identifies the application
    across all Amazon Web Services Regions. Format is arn:aws:gameliftstreams:[AWS Region]:[AWS
    account]:application/[resource ID]."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """An ID that uniquely identifies the application resource. Example ID: a-9ZY8X7Wv6."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable label for the application. You can edit this value."""

    status: Optional[StatusAmazonGameLiftApplicationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the application resource. Possible statuses include the following: INITIALIZED: Amazon
    GameLift Streams has received the request and is initiating the work flow to create an application. PROCESSING: The
    create application work flow is in process. Amazon GameLift Streams is copying the content and caching for future
    deployment in a stream group. READY: The application is ready to deploy in a stream group. ERROR: An error occurred
    when setting up the application. For more information about the error, call GetApplication and refer to
    StatusReason. DELETING: Amazon GameLift S"""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    runtime_environment: Optional[RuntimeEnvironment] = Field(default=UNSET, alias="RuntimeEnvironment")


class ApplicationSummaryDict(TypedDict):
    arn: str
    id: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAmazonGameLiftApplicationsApiOrStr]
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    runtime_environment: NotRequired[RuntimeEnvironmentDict]
