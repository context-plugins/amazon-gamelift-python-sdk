from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_group_port_mapping import ContainerGroupPortMapping, ContainerGroupPortMappingDict
from .enums.container_group_type_describe_container_group_port_mappings_output import (
    ContainerGroupTypeDescribeContainerGroupPortMappingsOutputOrStr,
)


class DescribeContainerGroupPortMappingsOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the container fleet."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912. In a GameLift fleet ARN, the resource ID
    matches the FleetId value."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The location of the fleet instance, expressed as an Amazon Web Services Region code, such as us-west-2."""

    container_group_definition_arn: Optional[str] = Field(default=UNSET, alias="ContainerGroupDefinitionArn")
    """The Amazon Resource Name (ARN) that is assigned to the container group definition. The ARN value also identifies
    the specific container group definition version in use."""

    container_group_type: Optional[ContainerGroupTypeDescribeContainerGroupPortMappingsOutputOrStr] = Field(
        default=UNSET, alias="ContainerGroupType"
    )
    """The type of container group that was specified in the request. Valid values are GAME_SERVER or PER_INSTANCE."""

    compute_name: Optional[str] = Field(default=UNSET, alias="ComputeName")
    """A unique identifier for the compute resource running the game server container group. Returned when
    ContainerGroupType is GAME_SERVER."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """A unique identifier for the fleet instance. For GAME_SERVER requests, this is the instance running the specified
    compute. For PER_INSTANCE requests, this is the instance specified in the request."""

    container_group_port_mappings: Optional[list[ContainerGroupPortMapping]] = Field(
        default=UNSET, alias="ContainerGroupPortMappings"
    )
    """A list of ContainerGroupPortMapping objects that describe the port mappings for each container in the container
    group."""


class DescribeContainerGroupPortMappingsOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    location: NotRequired[str]
    container_group_definition_arn: NotRequired[str]
    container_group_type: NotRequired[ContainerGroupTypeDescribeContainerGroupPortMappingsOutputOrStr]
    compute_name: NotRequired[str]
    instance_id: NotRequired[str]
    container_group_port_mappings: NotRequired[list[ContainerGroupPortMappingDict]]
