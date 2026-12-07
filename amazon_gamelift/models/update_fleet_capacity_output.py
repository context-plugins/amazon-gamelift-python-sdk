from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_capacity_configuration import ManagedCapacityConfiguration, ManagedCapacityConfigurationDict


class UpdateFleetCapacityOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that was updated."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The remote location being updated, expressed as an Amazon Web Services Region code, such as us-west-2."""

    managed_capacity_configuration: Optional[ManagedCapacityConfiguration] = Field(
        default=UNSET, alias="ManagedCapacityConfiguration"
    )


class UpdateFleetCapacityOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    location: NotRequired[str]
    managed_capacity_configuration: NotRequired[ManagedCapacityConfigurationDict]
