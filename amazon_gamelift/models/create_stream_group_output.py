from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_application import DefaultApplication, DefaultApplicationDict
from .enums.status_reason_amazon_game_lift_streamgroups_api import StatusReasonAmazonGameLiftStreamgroupsApiOrStr
from .enums.status_updatinglocations import StatusUpdatinglocationsOrStr
from .enums.stream_class import StreamClassOrStr
from .gameliftstreams_location_state import GameliftstreamsLocationState, GameliftstreamsLocationStateDict


class CreateStreamGroupOutput(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) that is assigned to the stream group resource and that uniquely identifies the
    group across all Amazon Web Services Regions. Format is arn:aws:gameliftstreams:[AWS Region]:[AWS
    account]:streamgroup/[resource ID]."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A descriptive label for the stream group."""

    default_application: Optional[DefaultApplication] = Field(default=UNSET, alias="DefaultApplication")
    location_states: Optional[list[GameliftstreamsLocationState]] = Field(default=UNSET, alias="LocationStates")
    """This value is the set of locations, including their name, current status, and capacities. A location can be in
    one of the following states: ACTIVATING: Amazon GameLift Streams is preparing the location. You cannot stream from,
    scale the capacity of, or remove this location yet. ACTIVE: The location is provisioned with initial capacity. You
    can now stream from, scale the capacity of, or remove this location. ERROR: Amazon GameLift Streams failed to set up
    this location. The StatusReason field describes the error. You can remove this location and try to add it again.
    REMOVING: Amazon GameLift St"""

    stream_class: Optional[StreamClassOrStr] = Field(default=UNSET, alias="StreamClass")
    """The target stream quality for the stream group. A stream class can be one of the following: gen6n_pro_win2022
    (NVIDIA, pro) Supports applications with extremely high 3D scene complexity which require maximum resources. Runs
    applications on Microsoft Windows Server 2022 Base and supports DirectX 12. Compatible with Unreal Engine versions
    up through 5.6, 32 and 64-bit applications, and anti-cheat technology. Powered by NVIDIA L4 Tensor Core GPUs.
    Reference resolution: 1080p Reference frame rate: 60 fps Workload specifications: 16 vCPUs, 64 GB RAM, 24 GB VRAM
    Tenancy: Supports 1 concurrent stream"""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique ID value that is assigned to the resource when it's created. Format example: sg-1AB2C3De4."""

    status: Optional[StatusUpdatinglocationsOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the stream group resource. Possible statuses include the following: ACTIVATING: The stream
    group is deploying and isn't ready to host streams. ACTIVE: The stream group is ready to host streams.
    ACTIVE_WITH_ERRORS: One or more locations in the stream group are in an error state. Verify the details of
    individual locations and remove any locations which are in error. DELETING: Amazon GameLift Streams is in the
    process of deleting the stream group. ERROR: An error occurred when the stream group deployed. See StatusReason
    (returned by CreateStreamGroup, GetStreamGroup, and Upd"""

    status_reason: Optional[StatusReasonAmazonGameLiftStreamgroupsApiOrStr] = Field(default=UNSET, alias="StatusReason")
    """A short description of the reason that the stream group is in ERROR status. The possible reasons can be one of
    the following: internalError: The request can't process right now because of an issue with the server. Try again
    later. noAvailableInstances: Amazon GameLift Streams does not currently have enough available capacity to fulfill
    your request. Wait a few minutes and retry the request as capacity can shift frequently. You can also try to make
    the request using a different stream class or in another region."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    expires_at: Optional[str] = Field(default=UNSET, alias="ExpiresAt")
    """The time at which this stream group expires. Timestamps are expressed using in ISO8601 format, such as:
    2022-12-27T22:29:40+00:00 (UTC). After this time, you will no longer be able to update this stream group or use it
    to start stream sessions. Only Get and Delete operations will work on an expired stream group."""

    associated_applications: Optional[list[str]] = Field(default=UNSET, alias="AssociatedApplications")
    """A set of applications that this stream group is associated to. You can stream any of these applications by using
    this stream group. This value is a set of Amazon Resource Names (ARNs) that uniquely identify application resources.
    Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""


class CreateStreamGroupOutputDict(TypedDict):
    arn: str
    description: NotRequired[str]
    default_application: NotRequired[DefaultApplicationDict]
    location_states: NotRequired[list[GameliftstreamsLocationStateDict]]
    stream_class: NotRequired[StreamClassOrStr]
    id: NotRequired[str]
    status: NotRequired[StatusUpdatinglocationsOrStr]
    status_reason: NotRequired[StatusReasonAmazonGameLiftStreamgroupsApiOrStr]
    last_updated_at: NotRequired[str]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    associated_applications: NotRequired[list[str]]
