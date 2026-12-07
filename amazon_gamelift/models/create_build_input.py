from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operating_system_create_build_input import OperatingSystemCreateBuildInputOrStr
from .s3_location import S3Location, S3LocationDict
from .tag_model import TagModel, TagModelDict


class CreateBuildInput(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a build. Build names do not need to be unique. You can change this
    value later."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version information that is associated with a build or script. Version strings do not need to be unique. You can
    change this value later."""

    storage_location: Optional[S3Location] = Field(default=UNSET, alias="StorageLocation")
    operating_system: Optional[OperatingSystemCreateBuildInputOrStr] = Field(default=UNSET, alias="OperatingSystem")
    """The operating system that your game server binaries run on. This value determines the type of fleet resources
    that you use for this build. If your game build contains multiple executables, they all must run on the same
    operating system. You must specify a valid operating system in this request. There is no default value. You can't
    change a build's operating system later. Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more
    details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK version 4.x for
    Amazon GameLift Servers, first update the gam"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new build resource. Tags are developer defined key-value pairs. Tagging Amazon
    Web Services resources is useful for resource management, access management and cost allocation. For more
    information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference. Once the
    resource is created, you can use TagResource, UntagResource, and ListTagsForResource to add, remove, and view tags.
    The maximum tag limit may be lower than stated. See the Amazon Web Services General Reference for actual tagging
    limits."""

    server_sdk_version: Optional[str] = Field(default=UNSET, alias="ServerSdkVersion")
    """A server SDK version you used when integrating your game server build with Amazon GameLift Servers. For more
    information see Integrate games with custom game servers. By default Amazon GameLift Servers sets this value to
    4.0.2."""


class CreateBuildInputDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
    storage_location: NotRequired[S3LocationDict]
    operating_system: NotRequired[OperatingSystemCreateBuildInputOrStr]
    tags: NotRequired[list[TagModelDict]]
    server_sdk_version: NotRequired[str]
