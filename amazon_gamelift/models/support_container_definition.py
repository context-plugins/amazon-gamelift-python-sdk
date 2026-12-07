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


class SupportContainerDefinition(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="ContainerName")
    """The container definition identifier. Container names are unique within a container group definition."""

    depends_on: Optional[list[ContainerDependency]] = Field(default=UNSET, alias="DependsOn")
    """Indicates that the container relies on the status of other containers in the same container group during its
    startup and shutdown sequences. A container might have dependencies on multiple containers."""

    mount_points: Optional[list[ContainerMountPoint]] = Field(default=UNSET, alias="MountPoints")
    """A mount point that binds a path inside the container to a file or directory on the host system and lets it access
    the file or directory."""

    environment_override: Optional[list[ContainerEnvironment]] = Field(default=UNSET, alias="EnvironmentOverride")
    """A set of environment variables that's passed to the container on startup. See the
    ContainerDefinition::environment parameter in the Amazon Elastic Container Service API Reference."""

    essential: Optional[bool] = Field(default=UNSET, alias="Essential")
    """Indicates whether the container is vital to the container group. If an essential container fails, the entire
    container group restarts."""

    health_check: Optional[ContainerHealthCheck] = Field(default=UNSET, alias="HealthCheck")
    image_uri: Optional[str] = Field(default=UNSET, alias="ImageUri")
    """The URI to the image that Amazon GameLift Servers deploys to a container fleet. For a more specific identifier,
    see ResolvedImageDigest."""

    memory_hard_limit_mebibytes: Optional[int] = Field(default=UNSET, alias="MemoryHardLimitMebibytes")
    """The amount of memory that Amazon GameLift Servers makes available to the container. If memory limits aren't set
    for an individual container, the container shares the container group's total memory allocation. Related data type:
    ContainerGroupDefinition TotalMemoryLimitMebibytes"""

    port_configuration: Optional[ContainerPortConfiguration] = Field(default=UNSET, alias="PortConfiguration")
    resolved_image_digest: Optional[str] = Field(default=UNSET, alias="ResolvedImageDigest")
    """A unique and immutable identifier for the container image. The digest is a SHA 256 hash of the container image
    manifest."""

    vcpu: Optional[float] = Field(default=UNSET, alias="Vcpu")
    """The number of vCPU units that are reserved for the container. If no resources are reserved, the container shares
    the total vCPU limit for the container group. Related data type: ContainerGroupDefinition TotalVcpuLimit"""

    linux_capabilities: Optional[LinuxCapabilities] = Field(default=UNSET, alias="LinuxCapabilities")


class SupportContainerDefinitionDict(TypedDict):
    container_name: NotRequired[str]
    depends_on: NotRequired[list[ContainerDependencyDict]]
    mount_points: NotRequired[list[ContainerMountPointDict]]
    environment_override: NotRequired[list[ContainerEnvironmentDict]]
    essential: NotRequired[bool]
    health_check: NotRequired[ContainerHealthCheckDict]
    image_uri: NotRequired[str]
    memory_hard_limit_mebibytes: NotRequired[int]
    port_configuration: NotRequired[ContainerPortConfigurationDict]
    resolved_image_digest: NotRequired[str]
    vcpu: NotRequired[float]
    linux_capabilities: NotRequired[LinuxCapabilitiesDict]
