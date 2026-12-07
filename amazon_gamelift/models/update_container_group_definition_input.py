from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operating_system_update_container_group_definition_input import (
    OperatingSystemUpdateContainerGroupDefinitionInputOrStr,
)
from .enums.remove_attribute_amazon_game_lift_container_group_definition_api import (
    RemoveAttributeAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .game_server_container_definition_input import (
    GameServerContainerDefinitionInput,
    GameServerContainerDefinitionInputDict,
)
from .support_container_definition_input import SupportContainerDefinitionInput, SupportContainerDefinitionInputDict


class UpdateContainerGroupDefinitionInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive identifier for the container group definition. The name value must be unique in an Amazon Web
    Services Region."""

    game_server_container_definition: Optional[GameServerContainerDefinitionInput] = Field(
        default=UNSET, alias="GameServerContainerDefinition"
    )
    support_container_definitions: Optional[list[SupportContainerDefinitionInput]] = Field(
        default=UNSET, alias="SupportContainerDefinitions"
    )
    """One or more definitions for support containers in this group. You can define a support container in any type of
    container group. You can pass in your container definitions as a JSON file."""

    total_memory_limit_mebibytes: Optional[int] = Field(default=UNSET, alias="TotalMemoryLimitMebibytes")
    """The maximum amount of memory (in MiB) to allocate to the container group. All containers in the group share this
    memory. If you specify memory limits for an individual container, the total value must be greater than any
    individual container's memory limit."""

    total_vcpu_limit: Optional[float] = Field(default=UNSET, alias="TotalVcpuLimit")
    """The maximum amount of vCPU units to allocate to the container group (1 vCPU is equal to 1024 CPU units). All
    containers in the group share these resources. If you set vCPU reservations for individual containers, the total
    value must be equal to or greater than the sum of the Vcpu values for all containers in the group. For a game server
    container group, Amazon GameLift Servers requires either a total vCPU limit or a Vcpu value for the game server
    container. If the container group has a total vCPU limit, Amazon GameLift Servers uses this value to calculate how
    many game server container groups"""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """A description for this update to the container group definition."""

    source_version_number: Optional[int] = Field(default=UNSET, alias="SourceVersionNumber")
    """The container group definition version to update. The new version starts with values from the source version, and
    then updates values included in this request."""

    operating_system: Optional[OperatingSystemUpdateContainerGroupDefinitionInputOrStr] = Field(
        default=UNSET, alias="OperatingSystem"
    )
    """The platform that all containers in the group use. Containers in a group must run on the same operating system.
    Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more details in the Amazon Linux 2 FAQs. For game
    servers that are hosted on AL2 and use server SDK version 4.x for Amazon GameLift Servers, first update the game
    server build to server SDK 5.x, and then deploy to AL2023 instances. See Migrate to server SDK version 5."""

    remove_attributes: Optional[list[RemoveAttributeAmazonGameLiftContainerGroupDefinitionApiOrStr]] = Field(
        default=UNSET, alias="RemoveAttributes"
    )
    """If set, this update removes the container group's total vCPU limit, and the group's containers can use up to the
    instance's available vCPU. You can't remove the total vCPU limit from a per-instance container group. A game server
    container group needs either a total vCPU limit or a Vcpu value for the game server container. You can't set
    TotalVcpuLimit in the same request."""


class UpdateContainerGroupDefinitionInputDict(TypedDict):
    name: str
    game_server_container_definition: NotRequired[GameServerContainerDefinitionInputDict]
    support_container_definitions: NotRequired[list[SupportContainerDefinitionInputDict]]
    total_memory_limit_mebibytes: NotRequired[int]
    total_vcpu_limit: NotRequired[float]
    version_description: NotRequired[str]
    source_version_number: NotRequired[int]
    operating_system: NotRequired[OperatingSystemUpdateContainerGroupDefinitionInputOrStr]
    remove_attributes: NotRequired[list[RemoveAttributeAmazonGameLiftContainerGroupDefinitionApiOrStr]]
