from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_dependency import ContainerDependency, ContainerDependencyDict
from .container_environment import ContainerEnvironment, ContainerEnvironmentDict
from .container_mount_point import ContainerMountPoint, ContainerMountPointDict
from .container_port_configuration import ContainerPortConfiguration, ContainerPortConfigurationDict
from .linux_capabilities import LinuxCapabilities, LinuxCapabilitiesDict


class GameServerContainerDefinition(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="ContainerName")
    """The container definition identifier. Container names are unique within a container group definition."""

    depends_on: Optional[list[ContainerDependency]] = Field(default=UNSET, alias="DependsOn")
    """Indicates that the container relies on the status of other containers in the same container group during startup
    and shutdown sequences. A container might have dependencies on multiple containers."""

    mount_points: Optional[list[ContainerMountPoint]] = Field(default=UNSET, alias="MountPoints")
    """A mount point that binds a path inside the container to a file or directory on the host system and lets it access
    the file or directory."""

    environment_override: Optional[list[ContainerEnvironment]] = Field(default=UNSET, alias="EnvironmentOverride")
    """A set of environment variables that's passed to the container on startup. See the
    ContainerDefinition::environment parameter in the Amazon Elastic Container Service API Reference."""

    image_uri: Optional[str] = Field(default=UNSET, alias="ImageUri")
    """The URI to the image that Amazon GameLift Servers uses when deploying this container to a container fleet. For a
    more specific identifier, see ResolvedImageDigest."""

    port_configuration: Optional[ContainerPortConfiguration] = Field(default=UNSET, alias="PortConfiguration")
    resolved_image_digest: Optional[str] = Field(default=UNSET, alias="ResolvedImageDigest")
    """A unique and immutable identifier for the container image. The digest is a SHA 256 hash of the container image
    manifest."""

    server_sdk_version: Optional[str] = Field(default=UNSET, alias="ServerSdkVersion")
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


class GameServerContainerDefinitionDict(TypedDict):
    container_name: NotRequired[str]
    depends_on: NotRequired[list[ContainerDependencyDict]]
    mount_points: NotRequired[list[ContainerMountPointDict]]
    environment_override: NotRequired[list[ContainerEnvironmentDict]]
    image_uri: NotRequired[str]
    port_configuration: NotRequired[ContainerPortConfigurationDict]
    resolved_image_digest: NotRequired[str]
    server_sdk_version: NotRequired[str]
    linux_capabilities: NotRequired[LinuxCapabilitiesDict]
    vcpu: NotRequired[float]
