from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_application import DefaultApplication, DefaultApplicationDict
from .enums.status_updatinglocations import StatusUpdatinglocationsOrStr
from .enums.stream_class import StreamClassOrStr


class StreamGroupSummary(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """An Amazon Resource Name (ARN) that uniquely identifies the stream group resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """An ID that uniquely identifies the stream group resource. Example ID: sg-1AB2C3De4."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A descriptive label for the stream group."""

    default_application: Optional[DefaultApplication] = Field(default=UNSET, alias="DefaultApplication")
    stream_class: Optional[StreamClassOrStr] = Field(default=UNSET, alias="StreamClass")
    """The target stream quality for the stream group. A stream class can be one of the following: gen6n_pro_win2022
    (NVIDIA, pro) Supports applications with extremely high 3D scene complexity which require maximum resources. Runs
    applications on Microsoft Windows Server 2022 Base and supports DirectX 12. Compatible with Unreal Engine versions
    up through 5.6, 32 and 64-bit applications, and anti-cheat technology. Powered by NVIDIA L4 Tensor Core GPUs.
    Reference resolution: 1080p Reference frame rate: 60 fps Workload specifications: 16 vCPUs, 64 GB RAM, 24 GB VRAM
    Tenancy: Supports 1 concurrent stream"""

    status: Optional[StatusUpdatinglocationsOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the stream group resource. Possible statuses include the following: ACTIVATING: The stream
    group is deploying and isn't ready to host streams. ACTIVE: The stream group is ready to host streams.
    ACTIVE_WITH_ERRORS: One or more locations in the stream group are in an error state. Verify the details of
    individual locations and remove any locations which are in error. DELETING: Amazon GameLift Streams is in the
    process of deleting the stream group. ERROR: An error occurred when the stream group deployed. See StatusReason
    (returned by CreateStreamGroup, GetStreamGroup, and Upd"""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp that indicates when this resource was created. Timestamps are expressed using in ISO8601 format, such
    as: 2022-12-27T22:29:40+00:00 (UTC)."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    expires_at: Optional[str] = Field(default=UNSET, alias="ExpiresAt")
    """The time at which this stream group expires. Timestamps are expressed using in ISO8601 format, such as:
    2022-12-27T22:29:40+00:00 (UTC). After this time, you will no longer be able to update this stream group or use it
    to start stream sessions. Only Get and Delete operations will work on an expired stream group."""


class StreamGroupSummaryDict(TypedDict):
    arn: str
    id: NotRequired[str]
    description: NotRequired[str]
    default_application: NotRequired[DefaultApplicationDict]
    stream_class: NotRequired[StreamClassOrStr]
    status: NotRequired[StatusUpdatinglocationsOrStr]
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    expires_at: NotRequired[str]
