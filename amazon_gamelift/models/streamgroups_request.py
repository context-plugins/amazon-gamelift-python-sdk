from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stream_class_streamgroups_request import StreamClassStreamgroupsRequestOrStr
from .gameliftstreams_location_configuration import (
    GameliftstreamsLocationConfiguration,
    GameliftstreamsLocationConfigurationDict,
)


class StreamgroupsRequest(SdkBaseModel):
    description: str = Field(alias="Description")
    """A descriptive label for the stream group."""

    stream_class: StreamClassStreamgroupsRequestOrStr = Field(alias="StreamClass")
    """The target stream quality for sessions that are hosted in this stream group. Set a stream class that is
    appropriate to the type of content that you're streaming. Stream class determines the type of computing resources
    Amazon GameLift Streams uses and impacts the cost of streaming. The following options are available: A stream class
    can be one of the following: gen6n_pro_win2022 (NVIDIA, pro) Supports applications with extremely high 3D scene
    complexity which require maximum resources. Runs applications on Microsoft Windows Server 2022 Base and supports
    DirectX 12. Compatible with Unreal Engine"""

    default_application_identifier: Optional[str] = Field(default=UNSET, alias="DefaultApplicationIdentifier")
    """The unique identifier of the Amazon GameLift Streams application that you want to set as the default application
    in a stream group. The application that you specify must be in READY status. The default application is pre-cached
    on always-on compute resources, reducing stream startup times. Other applications are automatically cached as
    needed. If you do not link an application when you create a stream group, you will need to link one later, before
    you can start streaming, using AssociateApplications. This value is an Amazon Resource Name (ARN) or ID that
    uniquely identifies the application res"""

    location_configurations: Optional[list[GameliftstreamsLocationConfiguration]] = Field(
        default=UNSET, alias="LocationConfigurations"
    )
    """A set of one or more locations and the streaming capacity for each location."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new stream group resource. Tags are developer-defined key-value pairs. Tagging
    Amazon Web Services resources is useful for resource management, access management and cost allocation. See Tagging
    Amazon Web Services Resources in the Amazon Web Services General Reference. You can use TagResource to add tags,
    UntagResource to remove tags, and ListTagsForResource to view tags on existing resources."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique identifier that represents a client request. The request is idempotent, which ensures that an API
    request completes only once. When users send a request, Amazon GameLift Streams automatically populates this
    field."""


class StreamgroupsRequestDict(TypedDict):
    description: str
    stream_class: StreamClassStreamgroupsRequestOrStr
    default_application_identifier: NotRequired[str]
    location_configurations: NotRequired[list[GameliftstreamsLocationConfigurationDict]]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
