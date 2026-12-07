from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.container_group_type_create_container_group_definition_input import (
    ContainerGroupTypeCreateContainerGroupDefinitionInputOrStr,
)
from .game_server_container_definition_input import (
    GameServerContainerDefinitionInput,
    GameServerContainerDefinitionInputDict,
)
from .support_container_definition_input import SupportContainerDefinitionInput, SupportContainerDefinitionInputDict
from .tag_model import TagModel, TagModelDict


class CreateContainerGroupDefinitionInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive identifier for the container group definition. The name value must be unique in an Amazon Web
    Services Region."""

    container_group_type: Optional[ContainerGroupTypeCreateContainerGroupDefinitionInputOrStr] = Field(
        default=UNSET, alias="ContainerGroupType"
    )
    """The type of container group being defined. Container group type determines how Amazon GameLift Servers deploys
    the container group on each fleet instance. Default value: GAME_SERVER"""

    total_memory_limit_mebibytes: int = Field(alias="TotalMemoryLimitMebibytes")
    """The maximum amount of memory (in MiB) to allocate to the container group. All containers in the group share this
    memory. If you specify memory limits for an individual container, the total value must be greater than any
    individual container's memory limit. Default value: 1024"""

    total_vcpu_limit: Optional[float] = Field(default=UNSET, alias="TotalVcpuLimit")
    """The maximum amount of vCPU units to allocate to the container group (1 vCPU is equal to 1024 CPU units). All
    containers in the group share these resources. If you set vCPU reservations for individual containers, the total
    value must be equal to or greater than the sum of the Vcpu values for all containers in the group. This property is
    required for a per-instance container group. For a game server container group, Amazon GameLift Servers requires
    either a total vCPU limit or a Vcpu value for the game server container. If you set a total vCPU limit for a game
    server container group, Amazon Game"""

    game_server_container_definition: Optional[GameServerContainerDefinitionInput] = Field(
        default=UNSET, alias="GameServerContainerDefinition"
    )
    support_container_definitions: Optional[list[SupportContainerDefinitionInput]] = Field(
        default=UNSET, alias="SupportContainerDefinitions"
    )
    """One or more definition for support containers in this group. You can define a support container in any type of
    container group. You can pass in your container definitions as a JSON file."""

    operating_system: Literal["AMAZON_LINUX_2023"] = Field(default="AMAZON_LINUX_2023", alias="OperatingSystem")
    """The platform that all containers in the group use. Containers in a group must run on the same operating system.
    Default value: AMAZON_LINUX_2023 Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more details in
    the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK version 4.x for Amazon GameLift
    Servers, first update the game server build to server SDK 5.x, and then deploy to AL2023 instances. See Migrate to
    server SDK version 5."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """A description for the initial version of this container group definition."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the container group definition resource. Tags are developer-defined key-value
    pairs. Tagging Amazon Web Services resources is useful for resource management, access management and cost
    allocation. For more information, see Tagging Amazon Web Services Resources in the Amazon Web Services General
    Reference."""


class CreateContainerGroupDefinitionInputDict(TypedDict):
    name: str
    container_group_type: NotRequired[ContainerGroupTypeCreateContainerGroupDefinitionInputOrStr]
    total_memory_limit_mebibytes: int
    total_vcpu_limit: NotRequired[float]
    game_server_container_definition: NotRequired[GameServerContainerDefinitionInputDict]
    support_container_definitions: NotRequired[list[SupportContainerDefinitionInputDict]]
    operating_system: Literal["AMAZON_LINUX_2023"]
    version_description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
