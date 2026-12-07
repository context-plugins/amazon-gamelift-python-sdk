from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_dependency import ContainerDependency, ContainerDependencyDict
from .container_environment import ContainerEnvironment, ContainerEnvironmentDict
from .container_health_check import ContainerHealthCheck, ContainerHealthCheckDict
from .container_mount_point import ContainerMountPoint, ContainerMountPointDict
from .container_port_configuration import ContainerPortConfiguration, ContainerPortConfigurationDict
from .linux_capabilities import LinuxCapabilities, LinuxCapabilitiesDict


class SupportContainerDefinitionInput(SdkBaseModel):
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

    essential: Optional[bool] = Field(default=UNSET, alias="Essential")
    """Flags the container as vital for the container group to function properly. If an essential container fails, the
    entire container group restarts. At least one support container in a per-instance container group must be essential.
    When flagging a container as essential, also configure a health check so that the container can signal that it's
    healthy."""

    health_check: Optional[ContainerHealthCheck] = Field(default=UNSET, alias="HealthCheck")
    image_uri: str = Field(alias="ImageUri")
    """The location of the container image to deploy to a container fleet. Provide an image in an Amazon Elastic
    Container Registry public or private repository. The repository must be in the same Amazon Web Services account and
    Amazon Web Services Region where you're creating the container group definition. For limits on image size, see
    Amazon GameLift Servers endpoints and quotas. You can use any of the following image URI formats: Image ID only:
    [AWS account].dkr.ecr.[AWS region].amazonaws.com/[repository ID] Image ID and digest: [AWS account].dkr.ecr.[AWS
    region].amazonaws.com/[repository ID]@[di"""

    memory_hard_limit_mebibytes: Optional[int] = Field(default=UNSET, alias="MemoryHardLimitMebibytes")
    """A specified amount of memory (in MiB) to reserve for this container. If you don't specify a container-specific
    memory limit, the container shares the container group's total memory allocation. Related data type:
    ContainerGroupDefinition TotalMemoryLimitMebibytes"""

    port_configuration: Optional[ContainerPortConfiguration] = Field(default=UNSET, alias="PortConfiguration")
    vcpu: Optional[float] = Field(default=UNSET, alias="Vcpu")
    """The number of vCPU units to reserve for this container. The container can use more resources when needed, if
    available. If you don't reserve vCPU units for this container, it shares the container group's total vCPU limit.
    Related data type: ContainerGroupDefinition TotalVcpuLimit"""

    linux_capabilities: Optional[LinuxCapabilities] = Field(default=UNSET, alias="LinuxCapabilities")


class SupportContainerDefinitionInputDict(TypedDict):
    container_name: str
    depends_on: NotRequired[list[ContainerDependencyDict]]
    mount_points: NotRequired[list[ContainerMountPointDict]]
    environment_override: NotRequired[list[ContainerEnvironmentDict]]
    essential: NotRequired[bool]
    health_check: NotRequired[ContainerHealthCheckDict]
    image_uri: str
    memory_hard_limit_mebibytes: NotRequired[int]
    port_configuration: NotRequired[ContainerPortConfigurationDict]
    vcpu: NotRequired[float]
    linux_capabilities: NotRequired[LinuxCapabilitiesDict]
