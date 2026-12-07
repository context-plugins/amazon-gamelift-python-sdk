from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.container_group_type import ContainerGroupTypeOrStr
from .enums.operating_system_amazon_game_lift_container_group_definition_api import (
    OperatingSystemAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .enums.status_amazon_game_lift_container_group_definition_api import (
    StatusAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .game_server_container_definition import GameServerContainerDefinition, GameServerContainerDefinitionDict
from .support_container_definition import SupportContainerDefinition, SupportContainerDefinitionDict


class ContainerGroupDefinition(SdkBaseModel):
    container_group_definition_arn: Optional[str] = Field(default=UNSET, alias="ContainerGroupDefinitionArn")
    """The Amazon Resource Name (ARN) that is assigned to an Amazon GameLift Servers ContainerGroupDefinition resource.
    It uniquely identifies the resource across all Amazon Web Services Regions. Format is
    arn:aws:gamelift:[region]::containergroupdefinition/[container group definition name]:[version]."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    operating_system: Optional[OperatingSystemAmazonGameLiftContainerGroupDefinitionApiOrStr] = Field(
        default=UNSET, alias="OperatingSystem"
    )
    """The platform that all containers in the container group definition run on. Amazon Linux 2 (AL2) will reach end of
    support on 6/30/2026. See more details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use
    server SDK version 4.x for Amazon GameLift Servers, first update the game server build to server SDK 5.x, and then
    deploy to AL2023 instances. See Migrate to server SDK version 5."""

    name: str = Field(alias="Name")
    """A descriptive identifier for the container group definition. The name value is unique in an Amazon Web Services
    Region."""

    container_group_type: Optional[ContainerGroupTypeOrStr] = Field(default=UNSET, alias="ContainerGroupType")
    """The type of container group. Container group type determines how Amazon GameLift Servers deploys the container
    group on each fleet instance."""

    total_memory_limit_mebibytes: Optional[int] = Field(default=UNSET, alias="TotalMemoryLimitMebibytes")
    """The amount of memory (in MiB) on a fleet instance to allocate for the container group. All containers in the
    group share these resources. You can set a limit for each container definition in the group. If individual
    containers have limits, this total value must be greater than any individual container's memory limit."""

    total_vcpu_limit: Optional[float] = Field(default=UNSET, alias="TotalVcpuLimit")
    """The amount of vCPU units on a fleet instance to allocate for the container group (1 vCPU is equal to 1024 CPU
    units). All containers in the group share these resources. You can set a vCPU reservation for each container
    definition in the group. If individual containers have reservations, this total value must be equal to or greater
    than the sum of the reservations for each container in the group. For a game server container group, if this
    property is set, Amazon GameLift Servers uses this value to calculate how many game server container groups fit on
    an instance. If this property isn't set, th"""

    game_server_container_definition: Optional[GameServerContainerDefinition] = Field(
        default=UNSET, alias="GameServerContainerDefinition"
    )
    support_container_definitions: Optional[list[SupportContainerDefinition]] = Field(
        default=UNSET, alias="SupportContainerDefinitions"
    )
    """The set of definitions for support containers in this group. A container group definition might have zero support
    container definitions. Support containers can be used in any type of container group."""

    version_number: Optional[int] = Field(default=UNSET, alias="VersionNumber")
    """Indicates the version of a particular container group definition. This number is incremented automatically when
    you update a container group definition. You can view, update, or delete individual versions or the entire container
    group definition."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """An optional description that was provided for a container group definition update. Each version can have a unique
    description."""

    status: Optional[StatusAmazonGameLiftContainerGroupDefinitionApiOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the container group definition resource. Values include: COPYING -- Amazon GameLift Servers is
    in the process of making copies of all container images that are defined in the group. While in this state, the
    resource can't be used to create a container fleet. READY -- Amazon GameLift Servers has copied the registry images
    for all containers that are defined in the group. You can use a container group definition in this status to create
    a container fleet. FAILED -- Amazon GameLift Servers failed to create a valid container group definition resource.
    For more details on the caus"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Additional information about a container group definition that's in FAILED status. Possible reasons include: An
    internal issue prevented Amazon GameLift Servers from creating the container group definition resource. Delete the
    failed resource and call CreateContainerGroupDefinition again. An access-denied message means that you don't have
    permissions to access the container image on ECR. See IAM permission examples for help setting up required IAM
    permissions for Amazon GameLift Servers. The ImageUri value for at least one of the containers in the container
    group definition was invalid or not"""


class ContainerGroupDefinitionDict(TypedDict):
    container_group_definition_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    operating_system: NotRequired[OperatingSystemAmazonGameLiftContainerGroupDefinitionApiOrStr]
    name: str
    container_group_type: NotRequired[ContainerGroupTypeOrStr]
    total_memory_limit_mebibytes: NotRequired[int]
    total_vcpu_limit: NotRequired[float]
    game_server_container_definition: NotRequired[GameServerContainerDefinitionDict]
    support_container_definitions: NotRequired[list[SupportContainerDefinitionDict]]
    version_number: NotRequired[int]
    version_description: NotRequired[str]
    status: NotRequired[StatusAmazonGameLiftContainerGroupDefinitionApiOrStr]
    status_reason: NotRequired[str]
