from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operating_system import OperatingSystemOrStr
from .enums.status import StatusOrStr


class Build(SdkBaseModel):
    build_id: Optional[str] = Field(default=UNSET, alias="BuildId")
    """A unique identifier for the build."""

    build_arn: Optional[str] = Field(default=UNSET, alias="BuildArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers build resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::build/build-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912. In a GameLift build ARN, the resource ID
    matches the BuildId value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a build. Build names do not need to be unique. It can be set using
    CreateBuild or UpdateBuild."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version information that is associated with a build or script. Version strings do not need to be unique."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the build. Possible build statuses include the following: INITIALIZED -- A new build has been
    defined, but no files have been uploaded. You cannot create fleets for builds that are in this status. When a build
    is successfully created, the build status is set to this value. READY -- The game build has been successfully
    uploaded. You can now create new fleets for this build. FAILED -- The game build upload failed. You cannot create
    new fleets for this build."""

    size_on_disk: Optional[int] = Field(default=UNSET, alias="SizeOnDisk")
    """File size of the uploaded game build, expressed in bytes. When the build status is INITIALIZED or when using a
    custom Amazon S3 storage location, this value is 0."""

    operating_system: Optional[OperatingSystemOrStr] = Field(default=UNSET, alias="OperatingSystem")
    """Operating system that the game server binaries are built to run on. This value determines the type of fleet
    resources that you can use for this build. Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more
    details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK version 4.x for
    Amazon GameLift Servers, first update the game server build to server SDK 5.x, and then deploy to AL2023 instances.
    See Migrate to server SDK version 5."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    server_sdk_version: Optional[str] = Field(default=UNSET, alias="ServerSdkVersion")
    """The Amazon GameLift Servers Server SDK version used to develop your game server."""


class BuildDict(TypedDict):
    build_id: NotRequired[str]
    build_arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    status: NotRequired[StatusOrStr]
    size_on_disk: NotRequired[int]
    operating_system: NotRequired[OperatingSystemOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    server_sdk_version: NotRequired[str]
