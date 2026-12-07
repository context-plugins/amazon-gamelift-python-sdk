from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_dependency import ContainerDependency, ContainerDependencyDict
from .container_environment import ContainerEnvironment, ContainerEnvironmentDict
from .container_mount_point import ContainerMountPoint, ContainerMountPointDict
from .container_port_configuration import ContainerPortConfiguration, ContainerPortConfigurationDict
from .linux_capabilities import LinuxCapabilities, LinuxCapabilitiesDict


class GameServerContainerDefinitionInput(SdkBaseModel):
    container_name: str = Field(alias="ContainerName")
    """A string that uniquely identifies the container definition within a container group."""

    depends_on: Optional[list[ContainerDependency]] = Field(default=UNSET, alias="DependsOn")
    """Establishes dependencies between this container and the status of other containers in the same container group. A
    container can have dependencies on multiple different containers. You can use dependencies to establish a
    startup/shutdown sequence across the container group. For example, you might specify that ContainerB has a START
    dependency on ContainerA. This dependency means that ContainerB can't start until after ContainerA has started. This
    dependency is reversed on shutdown, which means that ContainerB must shut down before ContainerA can shut down."""

    mount_points: Optional[list[ContainerMountPoint]] = Field(default=UNSET, alias="MountPoints")
    """A mount point that binds a path inside the container to a file or directory on the host system and lets it access
    the file or directory."""

    environment_override: Optional[list[ContainerEnvironment]] = Field(default=UNSET, alias="EnvironmentOverride")
    """A set of environment variables to pass to the container on startup. See the ContainerDefinition::environment
    parameter in the Amazon Elastic Container Service API Reference."""

    image_uri: str = Field(alias="ImageUri")
    """The location of the container image to deploy to a container fleet. Provide an image in an Amazon Elastic
    Container Registry public or private repository. The repository must be in the same Amazon Web Services account and
    Amazon Web Services Region where you're creating the container group definition. For limits on image size, see
    Amazon GameLift Servers endpoints and quotas. You can use any of the following image URI formats: Image ID only:
    [AWS account].dkr.ecr.[AWS region].amazonaws.com/[repository ID] Image ID and digest: [AWS account].dkr.ecr.[AWS
    region].amazonaws.com/[repository ID]@[di"""

    port_configuration: ContainerPortConfiguration = Field(alias="PortConfiguration")
    server_sdk_version: str = Field(alias="ServerSdkVersion")
    """The Amazon GameLift Servers server SDK version that the game server is integrated with. Only game servers using
    5.2.0 or higher are compatible with container fleets."""

    linux_capabilities: Optional[LinuxCapabilities] = Field(default=UNSET, alias="LinuxCapabilities")
    vcpu: Optional[float] = Field(default=UNSET, alias="Vcpu")
    """The number of vCPU units reserved for the game server container. The container can use more vCPU when it's
    available, up to the container group's total vCPU limit if one is set. If the container group has a total vCPU limit
    and the request doesn't set this value, Amazon GameLift Servers calculates the game server container's vCPU as the
    total vCPU limit minus the sum of the vCPU units reserved for the group's support containers. A game server
    container group needs either a total vCPU limit or this value. If the container group doesn't have a total vCPU
    limit, the group's containers can use up"""


class GameServerContainerDefinitionInputDict(TypedDict):
    container_name: str
    depends_on: NotRequired[list[ContainerDependencyDict]]
    mount_points: NotRequired[list[ContainerMountPointDict]]
    environment_override: NotRequired[list[ContainerEnvironmentDict]]
    image_uri: str
    port_configuration: ContainerPortConfigurationDict
    server_sdk_version: str
    linux_capabilities: NotRequired[LinuxCapabilitiesDict]
    vcpu: NotRequired[float]
