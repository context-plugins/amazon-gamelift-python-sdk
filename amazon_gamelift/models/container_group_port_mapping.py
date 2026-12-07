from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_port_mapping import ContainerPortMapping, ContainerPortMappingDict


class ContainerGroupPortMapping(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="ContainerName")
    """The name of the container, as defined in the container group definition."""

    container_runtime_id: Optional[str] = Field(default=UNSET, alias="ContainerRuntimeId")
    """The runtime ID for the container that's running in a compute. This value is unique within the compute."""

    container_port_mappings: Optional[list[ContainerPortMapping]] = Field(default=UNSET, alias="ContainerPortMappings")
    """A list of ContainerPortMapping objects that describe the port mappings for this container."""


class ContainerGroupPortMappingDict(TypedDict):
    container_name: NotRequired[str]
    container_runtime_id: NotRequired[str]
    container_port_mappings: NotRequired[list[ContainerPortMappingDict]]
