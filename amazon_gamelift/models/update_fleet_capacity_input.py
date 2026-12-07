from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_capacity_configuration import ManagedCapacityConfiguration, ManagedCapacityConfigurationDict


class UpdateFleetCapacityInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to update capacity settings for. You can use either the fleet ID or ARN
    value."""

    desired_instances: Optional[int] = Field(default=UNSET, alias="DesiredInstances")
    """The number of Amazon EC2 instances you want to maintain in the specified fleet location. This value must fall
    between the minimum and maximum size limits. Changes in desired instance value can take up to 1 minute to be
    reflected when viewing the fleet's capacity settings."""

    min_size: Optional[int] = Field(default=UNSET, alias="MinSize")
    """The minimum number of instances that are allowed in the specified fleet location. If this parameter is not set,
    the default is 0. This parameter cannot be set when using a ManagedCapacityConfiguration where ZeroCapacityStrategy
    has a value of SCALE_TO_AND_FROM_ZERO."""

    max_size: Optional[int] = Field(default=UNSET, alias="MaxSize")
    """The maximum number of instances that are allowed in the specified fleet location. If this parameter is not set,
    the default is 1."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The name of a remote location to update fleet capacity settings for, in the form of an Amazon Web Services Region
    code such as us-west-2."""

    managed_capacity_configuration: Optional[ManagedCapacityConfiguration] = Field(
        default=UNSET, alias="ManagedCapacityConfiguration"
    )


class UpdateFleetCapacityInputDict(TypedDict):
    fleet_id: str
    desired_instances: NotRequired[int]
    min_size: NotRequired[int]
    max_size: NotRequired[int]
    location: NotRequired[str]
    managed_capacity_configuration: NotRequired[ManagedCapacityConfigurationDict]
