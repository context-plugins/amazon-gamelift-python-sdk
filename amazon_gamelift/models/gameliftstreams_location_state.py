from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_game_lift_operations_api import StatusAmazonGameLiftOperationsApiOrStr
from .vpc_transit_configuration_response import VpcTransitConfigurationResponse, VpcTransitConfigurationResponseDict


class GameliftstreamsLocationState(SdkBaseModel):
    location_name: Optional[str] = Field(default=UNSET, alias="LocationName")
    """A location's name. For example, us-east-1. For a complete list of locations that Amazon GameLift Streams
    supports, refer to Regions, quotas, and limitations in the Amazon GameLift Streams Developer Guide."""

    status: Optional[StatusAmazonGameLiftOperationsApiOrStr] = Field(default=UNSET, alias="Status")
    """This value is set of locations, including their name, current status, and capacities. A location can be in one of
    the following states: ACTIVATING: Amazon GameLift Streams is preparing the location. You cannot stream from, scale
    the capacity of, or remove this location yet. ACTIVE: The location is provisioned with initial capacity. You can now
    stream from, scale the capacity of, or remove this location. ERROR: Amazon GameLift Streams failed to set up this
    location. The StatusReason field describes the error. You can remove this location and try to add it again.
    REMOVING: Amazon GameLift Stream"""

    always_on_capacity: Optional[int] = Field(default=UNSET, alias="AlwaysOnCapacity")
    """This setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released
    back to the service. You pay for this base level of capacity at all times, whether used or idle."""

    on_demand_capacity: Optional[int] = Field(default=UNSET, alias="OnDemandCapacity")
    """The streaming capacity that Amazon GameLift Streams can allocate in response to stream requests, and then
    de-allocate when the session has terminated. This offers a cost control measure at the expense of a greater startup
    time (typically under 5 minutes). Default is 0 when creating a stream group or adding a location."""

    target_idle_capacity: Optional[int] = Field(default=UNSET, alias="TargetIdleCapacity")
    """This indicates idle capacity which the service pre-allocates and holds for you in anticipation of future
    activity. This helps to insulate your users from capacity-allocation delays. You pay for capacity which is held in
    this intentional idle state."""

    maximum_capacity: Optional[int] = Field(default=UNSET, alias="MaximumCapacity")
    """This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few
    minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to you
    until it is released."""

    requested_capacity: Optional[int] = Field(default=UNSET, alias="RequestedCapacity")
    """This value is the always-on capacity that you most recently requested for a stream group. You request capacity
    separately for each location in a stream group. In response to an increase in requested capacity, Amazon GameLift
    Streams attempts to provision compute resources to make the stream group's allocated capacity meet requested
    capacity. When always-on capacity is decreased, it can take a few minutes to deprovision allocated capacity to match
    the requested capacity."""

    allocated_capacity: Optional[int] = Field(default=UNSET, alias="AllocatedCapacity")
    """This value is the stream capacity that Amazon GameLift Streams has provisioned in a stream group that can respond
    immediately to stream requests. It includes resources that are currently streaming and resources that are idle and
    ready to respond to stream requests. When target-idle capacity is configured, the idle resources include the
    capacity buffer maintained beyond ongoing sessions. You pay for this capacity whether it's in use or not. After
    making changes to capacity, it can take a few minutes for the allocated capacity count to reflect the change while
    compute resources are allocated or"""

    idle_capacity: Optional[int] = Field(default=UNSET, alias="IdleCapacity")
    """This value is the amount of allocated capacity that is not currently streaming. It represents the stream group's
    ability to respond immediately to new stream requests with near-instant startup time."""

    internal_vpc_ipv4_cidr_block: Optional[str] = Field(default=UNSET, alias="InternalVpcIpv4CidrBlock")
    """The CIDR block of the service VPC for this location. Add this CIDR block to your VPC route table to enable
    traffic routing through the Transit Gateway."""

    vpc_transit_configuration: Optional[VpcTransitConfigurationResponse] = Field(
        default=UNSET, alias="VpcTransitConfiguration"
    )


class GameliftstreamsLocationStateDict(TypedDict):
    location_name: NotRequired[str]
    status: NotRequired[StatusAmazonGameLiftOperationsApiOrStr]
    always_on_capacity: NotRequired[int]
    on_demand_capacity: NotRequired[int]
    target_idle_capacity: NotRequired[int]
    maximum_capacity: NotRequired[int]
    requested_capacity: NotRequired[int]
    allocated_capacity: NotRequired[int]
    idle_capacity: NotRequired[int]
    internal_vpc_ipv4_cidr_block: NotRequired[str]
    vpc_transit_configuration: NotRequired[VpcTransitConfigurationResponseDict]
