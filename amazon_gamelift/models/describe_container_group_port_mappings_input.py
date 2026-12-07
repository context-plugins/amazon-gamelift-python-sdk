from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.container_group_type_describe_container_group_port_mappings_input import (
    ContainerGroupTypeDescribeContainerGroupPortMappingsInputOrStr,
)


class DescribeContainerGroupPortMappingsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the container fleet. You can use either the fleet ID or ARN value."""

    container_group_type: ContainerGroupTypeDescribeContainerGroupPortMappingsInputOrStr = Field(
        alias="ContainerGroupType"
    )
    """The type of container group to retrieve port mappings for. GAME_SERVER -- Get port mappings for a game server
    container group. PER_INSTANCE -- Get port mappings for a per-instance container group."""

    compute_name: Optional[str] = Field(default=UNSET, alias="ComputeName")
    """A unique identifier for the compute resource for which to retrieve port mappings. For a container fleet, a
    compute represents a game server container group running on a fleet instance. You can use either the compute name or
    ARN value. When ContainerGroupType is GAME_SERVER, this parameter is required. When ContainerGroupType is
    PER_INSTANCE, do not provide this parameter. If you provide a compute name with PER_INSTANCE, the request fails with
    an InvalidRequestException."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """A unique identifier for the fleet instance to retrieve port mappings for. When ContainerGroupType is
    PER_INSTANCE, this parameter is required. When ContainerGroupType is GAME_SERVER, this parameter is optional. If you
    provide an instance ID, it must match the instance that's running the specified compute. If the instance ID doesn't
    match, the request fails with an InvalidRequestException."""

    container_name: Optional[str] = Field(default=UNSET, alias="ContainerName")
    """A container name to filter the results. When provided, the operation returns port mappings for the specified
    container only. If no container with the specified name exists in the container group, the request fails with a
    NotFoundException. If not provided, the operation returns port mappings for all containers in the container
    group."""


class DescribeContainerGroupPortMappingsInputDict(TypedDict):
    fleet_id: str
    container_group_type: ContainerGroupTypeDescribeContainerGroupPortMappingsInputOrStr
    compute_name: NotRequired[str]
    instance_id: NotRequired[str]
    container_name: NotRequired[str]
