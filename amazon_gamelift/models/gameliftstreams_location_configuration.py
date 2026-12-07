from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_transit_configuration import VpcTransitConfiguration, VpcTransitConfigurationDict


class GameliftstreamsLocationConfiguration(SdkBaseModel):
    location_name: str = Field(alias="LocationName")
    """A location's name. For example, us-east-1. For a complete list of locations that Amazon GameLift Streams
    supports, refer to Regions, quotas, and limitations in the Amazon GameLift Streams Developer Guide."""

    always_on_capacity: Optional[int] = Field(default=UNSET, alias="AlwaysOnCapacity")
    """This setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released
    back to the service. You pay for this base level of capacity at all times, whether used or idle."""

    on_demand_capacity: Optional[int] = Field(default=UNSET, alias="OnDemandCapacity")
    """This field is deprecated. Use MaximumCapacity instead. This parameter cannot be used with MaximumCapacity or
    TargetIdleCapacity in the same location configuration. The streaming capacity that Amazon GameLift Streams can
    allocate in response to stream requests, and then de-allocate when the session has terminated. This offers a cost
    control measure at the expense of a greater startup time (typically under 5 minutes). Default is 0 when creating a
    stream group or adding a location."""

    target_idle_capacity: Optional[int] = Field(default=UNSET, alias="TargetIdleCapacity")
    """This indicates idle capacity which the service pre-allocates and holds for you in anticipation of future
    activity. This helps to insulate your users from capacity-allocation delays. You pay for capacity which is held in
    this intentional idle state."""

    maximum_capacity: Optional[int] = Field(default=UNSET, alias="MaximumCapacity")
    """This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few
    minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to you
    until it is released."""

    vpc_transit_configuration: Optional[VpcTransitConfiguration] = Field(default=UNSET, alias="VpcTransitConfiguration")


class GameliftstreamsLocationConfigurationDict(TypedDict):
    location_name: str
    always_on_capacity: NotRequired[int]
    on_demand_capacity: NotRequired[int]
    target_idle_capacity: NotRequired[int]
    maximum_capacity: NotRequired[int]
    vpc_transit_configuration: NotRequired[VpcTransitConfigurationDict]
