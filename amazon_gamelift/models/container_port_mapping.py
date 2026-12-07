from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_container_port_mapping import ProtocolContainerPortMappingOrStr


class ContainerPortMapping(SdkBaseModel):
    container_port: Optional[int] = Field(default=UNSET, alias="ContainerPort")
    """The port number on the container. This port is defined in the container group definition. Container port numbers
    must be unique within a container group definition."""

    connection_port: Optional[int] = Field(default=UNSET, alias="ConnectionPort")
    """The port number on the fleet instance that maps to the container port. Connection ports are assigned by Amazon
    GameLift Servers when the container group is deployed to an instance."""

    protocol: Optional[ProtocolContainerPortMappingOrStr] = Field(default=UNSET, alias="Protocol")
    """The network protocol for the port mapping. Valid values are TCP or UDP."""


class ContainerPortMappingDict(TypedDict):
    container_port: NotRequired[int]
    connection_port: NotRequired[int]
    protocol: NotRequired[ProtocolContainerPortMappingOrStr]
