from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_counts import Ec2InstanceCounts, Ec2InstanceCountsDict
from .enums.instance_type_fleet_capacity import InstanceTypeFleetCapacityOrStr
from .game_server_container_group_counts import GameServerContainerGroupCounts, GameServerContainerGroupCountsDict
from .managed_capacity_configuration import ManagedCapacityConfiguration, ManagedCapacityConfigurationDict


class FleetCapacity(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet associated with the location."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    instance_type: Optional[InstanceTypeFleetCapacityOrStr] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type that is used for instances in a fleet. Instance type determines the computing
    resources in use, including CPU, memory, storage, and networking capacity. See Amazon Elastic Compute Cloud Instance
    Types for detailed descriptions."""

    instance_counts: Optional[Ec2InstanceCounts] = Field(default=UNSET, alias="InstanceCounts")
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location for the instance count information, expressed as an Amazon Web Services Region code, such as
    us-west-2."""

    game_server_container_group_counts: Optional[GameServerContainerGroupCounts] = Field(
        default=UNSET, alias="GameServerContainerGroupCounts"
    )
    managed_capacity_configuration: Optional[ManagedCapacityConfiguration] = Field(
        default=UNSET, alias="ManagedCapacityConfiguration"
    )


class FleetCapacityDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    instance_type: NotRequired[InstanceTypeFleetCapacityOrStr]
    instance_counts: NotRequired[Ec2InstanceCountsDict]
    location: NotRequired[str]
    game_server_container_group_counts: NotRequired[GameServerContainerGroupCountsDict]
    managed_capacity_configuration: NotRequired[ManagedCapacityConfigurationDict]
